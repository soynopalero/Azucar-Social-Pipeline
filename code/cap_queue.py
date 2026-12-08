#!/usr/bin/env python3
"""
cap_queue.py
------------
Enforce a GLOBAL daily posting cap across every event in posts_queue.json.

Why this exists as a separate pass
----------------------------------
cadence_engine.py schedules each event in isolation: 3 posts a week at four
weeks out, 5 at two weeks, then every remaining day the week of. That rule is
fine for one event and catastrophic for twelve, because nothing anywhere adds
them up. With a dozen events overlapping it stacked 20-36 posts a day, all at
11:00 and 19:00.

The measured cost of that, from data/insights/ig_media.json (Jun 1 - Sep 20,
105 days of Instagram posts with real reach):

    posts that day   reach per post   total reach that day
    1-2                        335                     572
    3-5                        288                   1,268
    6-9                        179                   1,996
    10-14                      148                   2,071
    15+                        106                   2,511

Going from 1-2 up to 3-5 more than doubles the people reached while each post
loses only 14%. Going from 6-9 to 10-14 moves the total 4% while every post
loses another 17% — that is the range we were living in, paying real audience
fatigue for nothing. Hence a default cap of 4 slots per day, inside the band
where posts still carry their own weight.

A cap cannot live inside the per-event scheduler, because a per-event function
cannot see the other eleven events. So it runs here, over the whole queue, and
is the single place that decides how busy a day is allowed to get.

What it keeps when a day is over cap
------------------------------------
Nearest-to-event first. A "tonight" post is the one that fills a room; a
save-the-date three weeks out is the one nobody needed. Ties break toward the
evening slot, which out-reaches morning in our own numbers (139 vs 121 median).

One SLOT is one Instagram entry plus one Facebook entry, and they are kept or
dropped together — Facebook mirrors Instagram, so splitting a pair would leave
a post on one platform and a hole on the other.

Only `pending` entries are ever touched. Posted and failed entries are history.
Dropped entries are written to archive/posts_dropped.json, not deleted.

Stories get the same treatment in their own tray (apply_story_cap): at most
STORY_CAP story slots per day — a slot is again one Instagram + one Facebook
entry, so that is STORY_CAP stories per platform per day — nearest event
first. Stories had no cap at all until Oct 2026, which is how ten of them
landed on Instagram in ninety seconds one morning. The cadence engine applies
it every time it saves stories; the CLI here reports it alongside the feed cap.

Usage:
    python code/cap_queue.py --dry-run      # report only, write nothing
    python code/cap_queue.py                # apply, cap of 4
    python code/cap_queue.py --cap 6        # a looser cap
    python code/cap_queue.py --selftest     # offline rule check
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

REPO_ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = REPO_ROOT / "posts_queue.json"
DROPPED_PATH = REPO_ROOT / "archive" / "posts_dropped.json"
LOCAL_TZ = ZoneInfo("America/Los_Angeles")

# Pedro's limits (2026-10-26): no more than 2 feed posts and 5 stories a day,
# per platform. A slot is one Instagram + one Facebook entry.
DEFAULT_CAP = 2
STORY_CAP = 5   # story slots per day (= stories per platform per day)

# Who wins when a day is over cap (2026-10-26): a marquee show first, then a
# new night (Launch), then a one-off, and a recurring every-week night last.
# Within a tier, nearest-to-event first. Entries written before tiers existed
# carry none and rank with the one-offs.
TIER_RANK = {"marquee": 0, "big show": 0, "launch": 1, "one-time": 2, "every week": 3}
DEFAULT_TIER_RANK = 2

# A recurring night only needs reminding once a week, whatever the engine
# queued for it: of its slots that fall in the same Mon-Sun week, only the one
# nearest the night survives (the day-of story), in each tray.
WEEKLY_ONCE_TIERS = {"every week"}

# Evening beats morning on reach in our own data (median 139 vs 121), so when
# two slots are equally close to their event, the morning one yields first.
SLOT_RANK = {"evening": 0, "afternoon": 1, "morning": 2}


def local_day(iso: str) -> dt.date | None:
    try:
        return dt.datetime.fromisoformat(iso).astimezone(LOCAL_TZ).date()
    except (ValueError, TypeError):
        return None


def tier_rank(entry: dict) -> int:
    return TIER_RANK.get(entry.get("tier"), DEFAULT_TIER_RANK)


def days_until_event(entry: dict) -> int:
    """Distance from its event, in days. Lower wins within a tier.

    An entry with no readable event date sorts last rather than being dropped
    outright: we cannot prove it is low value, and silently discarding a post
    we failed to parse is the wrong kind of mistake.
    """
    sched = local_day(entry.get("scheduled_for_utc") or "")
    raw = entry.get("event_date")
    if not sched or not raw:
        return 10_000
    try:
        return (dt.date.fromisoformat(str(raw)[:10]) - sched).days
    except ValueError:
        return 10_000


def priority(entry: dict) -> tuple:
    """Sort key for who keeps a day: tier first, then nearest event, then
    evening over morning (evening out-reaches morning in our own numbers)."""
    return (tier_rank(entry), days_until_event(entry), SLOT_RANK.get(entry.get("slot"), 9))


def week_of(day: dt.date) -> tuple:
    return day.isocalendar()[:2]


def slot_key(entry: dict) -> tuple:
    """One posting moment for one event — the unit kept or dropped together."""
    return (entry.get("campaign"), entry.get("scheduled_for_utc"))


def _is_story(p: dict) -> bool:
    return p.get("format") == "story"


def is_pinned(p: dict) -> bool:
    """A hand-placed entry the cap must leave alone (`"pinned": true`).

    The cap is the engine arguing with itself; a human overruling it for one
    show is a different thing. A pinned entry is neither dropped nor counted,
    so it sits on top of the day's budget rather than inside it (first use:
    Vida Amore Red Party, 2026-12-08, Pedro's call). Nothing sets this
    automatically — it is for posts added by hand, and the person adding one
    takes on the audience-fatigue trade-off the cap normally makes for them.
    """
    return bool(p.get("pinned"))


def plan(posts: list[dict], cap: int, stories: bool = False) -> tuple[set, dict]:
    """Decide which slot keys survive. Returns (keep_keys, per_day_report).

    Feed posts and stories are capped separately (stories=False / True): they
    live in different trays on Instagram and never crowd each other, so a busy
    story day should not cost a feed post or vice versa.

    Pure: takes the queue, returns a decision. Nothing is written here, so the
    dry run and the real run cannot drift apart — they call this same function.
    """
    slots: dict[tuple, list] = defaultdict(list)
    for p in posts:
        if p.get("status") == "pending" and _is_story(p) == stories and not is_pinned(p):
            slots[slot_key(p)].append(p)

    by_day: dict[dt.date, list] = defaultdict(list)
    undated = []
    for key, entries in slots.items():
        day = local_day(key[1] or "")
        (by_day[day] if day else undated).append((key, entries))

    keep: set = {k for k, _ in undated}  # unschedulable: leave alone
    report: dict = {}

    def dropped_row(k, e, why=None):
        row = {"campaign": k[0], "when": k[1], "slot": e[0].get("slot"),
               "days_out": days_until_event(e[0])}
        if why:
            row["why"] = why
        return row

    # Recurring nights: one slot per campaign per Mon-Sun week, the one nearest
    # the night. Decided before the daily cap so the surviving slot still
    # competes for its day on tier (last) like everything else.
    weekly: dict[tuple, list] = defaultdict(list)
    for day, items in by_day.items():
        for key, entries in items:
            if entries[0].get("tier") in WEEKLY_ONCE_TIERS:
                weekly[(key[0], week_of(day))].append((day, key, entries))
    weekly_dropped: set = set()
    for group in weekly.values():
        if len(group) <= 1:
            continue
        group.sort(key=lambda dke: (priority(dke[2][0]), dke[1][1] or ""))
        for day, key, entries in group[1:]:
            weekly_dropped.add(key)
            rep = report.setdefault(day, {"before": 0, "after": 0, "dropped": []})
            rep["dropped"].append(dropped_row(key, entries, "recurring night: once a week"))

    for day, items in sorted(by_day.items()):
        items = [(k, e) for k, e in items if k not in weekly_dropped]
        items.sort(key=lambda ke: (priority(ke[1][0]), ke[0][1] or ""))
        kept = items[:cap]
        dropped = items[cap:]
        keep.update(k for k, _ in kept)
        if dropped or day in report:
            rep = report.setdefault(day, {"before": 0, "after": 0, "dropped": []})
            rep["before"] = len(items) + sum(1 for r in rep["dropped"] if r.get("why"))
            rep["after"] = len(kept)
            rep["dropped"] += [dropped_row(k, e) for k, e in dropped]
    return keep, report


def apply_cap(posts: list[dict], cap: int = DEFAULT_CAP) -> tuple[list, list]:
    """Split a queue into (kept, dropped) under the daily cap.

    The shared entry point: both the CLI below and cadence_engine.py call this,
    so the cap can never mean one thing when a human runs it and another when
    the engine does.
    """
    keep, _ = plan(posts, cap)
    kept, dropped = [], []
    for p in posts:
        if p.get("status") != "pending" or _is_story(p) or is_pinned(p) or slot_key(p) in keep:
            kept.append(p)
        else:
            dropped.append(p)
    return kept, dropped


def apply_story_cap(posts: list[dict], cap: int = STORY_CAP) -> tuple[list, list]:
    """Split a queue into (kept, dropped) under the daily STORY cap.

    Mirrors apply_cap for the story tray: nearest-to-event first, the IG+FB
    pair of a slot kept or dropped together, feed entries and history untouched.
    """
    keep, _ = plan(posts, cap, stories=True)
    kept, dropped = [], []
    for p in posts:
        if p.get("status") != "pending" or not _is_story(p) or is_pinned(p) or slot_key(p) in keep:
            kept.append(p)
        else:
            dropped.append(p)
    return kept, dropped


def load(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return default


def selftest() -> int:
    def entry(camp, when, slot, event, status="pending", platform="instagram", tier=None):
        e = {
            "campaign": camp, "scheduled_for_utc": when, "slot": slot,
            "event_date": event, "status": status, "platform": platform,
            "id": f"{camp}_{when}_{platform}",
        }
        if tier:
            e["tier"] = tier
        return e

    # Five slots on one day, cap 2: the two nearest their events survive.
    day = "2026-10-01T18:00:00+00:00"
    posts = []
    for camp, ev in [("a", "2026-10-01"), ("b", "2026-10-02"), ("c", "2026-10-20"),
                     ("d", "2026-10-25"), ("e", "2026-11-01")]:
        when = f"2026-10-01T{18 + len(posts) // 2:02d}:00:00+00:00"
        posts += [entry(camp, when, "evening", ev),
                  entry(camp, when, "evening", ev, platform="facebook")]
    keep, report = plan(posts, cap=2)
    assert len(keep) == 2, keep
    assert {k[0] for k in keep} == {"a", "b"}, keep
    assert report[dt.date(2026, 10, 1)]["before"] == 5

    # Both platforms of a surviving slot survive together.
    survivors = [p for p in posts if slot_key(p) in keep]
    assert len(survivors) == 4
    assert {p["platform"] for p in survivors} == {"instagram", "facebook"}

    # Posted and failed entries are invisible to the cap.
    hist = [entry("z", "2026-10-01T18:00:00+00:00", "evening", "2026-10-01", status="posted"),
            entry("y", "2026-10-01T18:00:00+00:00", "evening", "2026-10-01", status="failed")]
    keep2, _ = plan(hist, cap=1)
    assert keep2 == set(), keep2

    # A day already under cap is untouched and unreported.
    one = [entry("a", "2026-10-05T18:00:00+00:00", "evening", "2026-10-05")]
    keep3, rep3 = plan(one, cap=4)
    assert len(keep3) == 1 and rep3 == {}

    # Ties on distance break toward evening. Both of these land on Pacific
    # Oct 7 — 18:00 UTC is 11:00 PT that morning, and Oct 8 02:00 UTC is
    # 19:00 PT the same evening. Getting that wrong is how a "same day" test
    # quietly becomes a two-day test that passes for the wrong reason.
    tie = [entry("m", "2026-10-07T18:00:00+00:00", "morning", "2026-10-10"),
           entry("n", "2026-10-08T02:00:00+00:00", "evening", "2026-10-10")]
    assert local_day(tie[0]["scheduled_for_utc"]) == local_day(tie[1]["scheduled_for_utc"])
    keep4, _ = plan(tie, cap=1)
    assert [k[0] for k in keep4] == ["n"], keep4

    # An unparseable event date is kept, not silently discarded.
    odd = [entry("q", "2026-10-09T18:00:00+00:00", "evening", "not-a-date")]
    keep5, _ = plan(odd, cap=4)
    assert len(keep5) == 1

    # Priority is by tier first: a marquee beats a one-off on the same day even
    # when the one-off is nearer its date (Pedro's rule, 2026-10-26).
    when = "2026-10-11T18:00:00+00:00"   # Oct 11, 11:00 PT
    race = [entry("big", when, "morning", "2026-10-21", tier="marquee"),
            entry("small", when, "morning", "2026-10-16", tier="one-time")]
    keep6, _ = plan(race, cap=1)
    assert [k[0] for k in keep6] == ["big"], keep6

    # Then a new night (Launch), then a one-off, then a recurring night.
    ladder = [entry("weekly", when, "morning", "2026-10-11", tier="every week"),
              entry("once", when, "morning", "2026-10-11", tier="one-time"),
              entry("new", when, "morning", "2026-10-11", tier="launch"),
              entry("big", when, "morning", "2026-10-11", tier="marquee")]
    keep7, _ = plan(ladder, cap=2)
    assert {k[0] for k in keep7} == {"big", "new"}, keep7
    keep7b, _ = plan(ladder, cap=3)
    assert {k[0] for k in keep7b} == {"big", "new", "once"}, keep7b

    # Entries predating tiers carry none and rank with the one-offs.
    assert tier_rank(entry("x", when, "morning", "2026-10-21")) == tier_rank(
        entry("x", when, "morning", "2026-10-21", tier="one-time"))
    assert days_until_event(entry("x", when, "morning", "2026-10-21")) == 10

    # A recurring night keeps one slot per Mon-Sun week: of three stories in
    # the week of Oct 12-18 (Mon-Sun) only the day-of one survives, while its
    # story in the following week is untouched.
    def wk(camp, when, event, tier="every week"):
        e = entry(camp, when, "morning", event, tier=tier)
        e["format"] = "story"
        return e
    weekly = [wk("kara", "2026-10-14T18:00:00+00:00", "2026-10-16"),   # Wed, 2 days out
              wk("kara", "2026-10-15T18:00:00+00:00", "2026-10-16"),   # Thu, day before
              wk("kara", "2026-10-16T18:00:00+00:00", "2026-10-16"),   # Fri, day of
              wk("kara", "2026-10-23T18:00:00+00:00", "2026-10-23"),   # next week's night
              wk("other", "2026-10-14T18:00:00+00:00", "2026-10-30", tier="marquee")]
    keep8, rep8 = plan(weekly, cap=5, stories=True)
    assert {k[1][:10] for k in keep8 if k[0] == "kara"} == {"2026-10-16", "2026-10-23"}, keep8
    assert ("other", "2026-10-14T18:00:00+00:00") in keep8
    assert all(r.get("why") for d in rep8.values() for r in d["dropped"]), rep8

    # apply_cap splits the same way plan() decides, and loses nothing:
    # every entry comes back in exactly one of the two lists.
    kept, dropped = apply_cap(posts, cap=2)
    assert len(kept) + len(dropped) == len(posts)
    assert all(p.get("status") == "pending" for p in dropped)
    assert {p["id"] for p in kept} | {p["id"] for p in dropped} == {p["id"] for p in posts}
    # Posted history survives any cap.
    kept2, dropped2 = apply_cap(hist, cap=0)
    assert kept2 == hist and dropped2 == []

    # --- stories: their own tray, their own cap ---
    def story(camp, when, event, platform="instagram", status="pending"):
        e = entry(camp, when, "morning", event, status=status, platform=platform)
        e["format"] = "story"
        e["id"] = "s_" + e["id"]
        return e

    # Six stories on one morning (the Oct 13 2026 pattern), cap 4: the four
    # events nearest their date survive, both platforms together.
    when = "2026-10-17T18:00:00+00:00"
    burst = []
    for camp, ev in [("a", "2026-10-17"), ("b", "2026-10-18"), ("c", "2026-10-22"),
                     ("d", "2026-10-28"), ("e", "2026-11-01"), ("f", "2026-11-10")]:
        burst += [story(camp, when, ev), story(camp, when, ev, platform="facebook")]
    kept_s, dropped_s = apply_story_cap(burst, cap=4)
    assert {p["campaign"] for p in kept_s} == {"a", "b", "c", "d"}, kept_s
    assert {p["campaign"] for p in dropped_s} == {"e", "f"}, dropped_s
    assert len(kept_s) == 8 and len(dropped_s) == 4
    assert all(p["format"] == "story" for p in dropped_s)

    # The two trays never see each other: a day with 6 story slots and 2 feed
    # slots loses stories only, and the feed cap ignores the stories.
    mixed = burst + [entry("x", when, "morning", "2026-10-17"),
                     entry("y", when, "morning", "2026-10-20")]
    kept_m, dropped_m = apply_story_cap(mixed, cap=4)
    assert all(p["format"] == "story" for p in dropped_m) and len(dropped_m) == 4
    kept_f, dropped_f = apply_cap(mixed, cap=1)
    assert [p["campaign"] for p in dropped_f] == ["y"], dropped_f
    assert sum(1 for p in kept_f if p.get("format") == "story") == 12

    # Posted stories are history, and a day under the cap is untouched.
    old = [story("z", when, "2026-10-17", status="posted")] * 1 + burst[:4]
    kept_o, dropped_o = apply_story_cap(old, cap=4)
    assert kept_o == old and dropped_o == []

    # A pinned entry (added by hand, "pinned": true) is neither dropped nor
    # counted: with cap 1 the pinned far-out post survives alongside the one
    # the cap picks, and it does not cost the day its slot.
    when = "2026-12-11T03:00:00+00:00"   # Dec 10, 19:00 PT
    pin = entry("hand", when, None, "2026-12-19", tier="marquee"); pin["pinned"] = True
    pin_fb = entry("hand", when, None, "2026-12-19", platform="facebook", tier="marquee"); pin_fb["pinned"] = True
    crowd = [entry("near", when, "evening", "2026-12-10", tier="marquee"),
             entry("far", when, "evening", "2026-12-18", tier="marquee"), pin, pin_fb]
    kept_p, dropped_p = apply_cap(crowd, cap=1)
    assert [p["campaign"] for p in dropped_p] == ["far"], dropped_p
    assert {p["campaign"] for p in kept_p} == {"near", "hand"}, kept_p
    spin = story("hand", when, "2026-12-19"); spin["pinned"] = True
    kept_sp, dropped_sp = apply_story_cap(burst + [spin], cap=4)
    assert spin in kept_sp and spin not in dropped_sp

    print("selftest: all checks passed")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cap", type=int, default=DEFAULT_CAP,
                    help=f"max posting slots per day across all events (default {DEFAULT_CAP})")
    ap.add_argument("--story-cap", type=int, default=STORY_CAP,
                    help=f"max story slots per day across all events (default {STORY_CAP})")
    ap.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    ap.add_argument("--selftest", action="store_true", help="offline rule check")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    queue = load(QUEUE_PATH, {"posts": []})
    posts = queue.get("posts", [])
    pending_before = sum(1 for p in posts if p.get("status") == "pending")

    _, report = plan(posts, args.cap)
    kept, dropped = apply_cap(posts, args.cap)
    _, story_report = plan(kept, args.story_cap, stories=True)
    kept, dropped_stories = apply_story_cap(kept, args.story_cap)
    dropped += dropped_stories

    print(f"Global cap: {args.cap} feed slots/day, {args.story_cap} story slots/day "
          f"(per platform per day)\n")
    if not report and not story_report:
        print("Every day is already at or under both caps — nothing to drop.")
        return 0

    for label, rep in (("feed", report), ("stories", story_report)):
        for day in sorted(rep):
            r = rep[day]
            print(f"  {day}  {label:<7} {r['before']:>2} slots -> {r['after']:>2}   "
                  f"(dropping {len(r['dropped'])})")
            for d in r["dropped"]:
                why = f" · {d['why']}" if d.get("why") else ""
                print(f"        - {d['campaign']} · {d['slot']} · {d['days_out']}d before its event{why}")

    print(f"\nPending entries: {pending_before} -> {pending_before - len(dropped)} "
          f"({len(dropped)} dropped, {len(dropped)//2} slots)")

    if args.dry_run:
        print("\n(dry run — nothing written)")
        return 0

    DROPPED_PATH.parent.mkdir(parents=True, exist_ok=True)
    archive = load(DROPPED_PATH, {"posts": []})
    known = {p.get("id") for p in archive.get("posts", [])}
    archive["posts"] = archive.get("posts", []) + [p for p in dropped if p.get("id") not in known]
    DROPPED_PATH.write_text(json.dumps(archive, indent=2, ensure_ascii=False), encoding="utf-8")

    queue["posts"] = kept
    QUEUE_PATH.write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")
    docs_copy = REPO_ROOT / "docs" / "posts_queue.json"
    if docs_copy.parent.exists():
        docs_copy.write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\nWrote {QUEUE_PATH.name}; dropped entries kept in "
          f"{DROPPED_PATH.relative_to(REPO_ROOT)} (nothing deleted).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
