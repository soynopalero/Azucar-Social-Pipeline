#!/usr/bin/env python3
"""
cadence_engine.py
-----------------
Read the Azucar Events Monday board and compute the social-media posting
SCHEDULE for each eligible event, following the agreed cadence.

Default run is a DRY-RUN preview (prints; --write saves docs/cadence_preview.md).

--enqueue adds the LIVE layer, driven by the Caption Status text column on Monday:
    (empty)/regenerate -> draft 4 caption variants (Claude) -> save to Monday ->
                          send to Telegram with Approve/Redraft buttons
    needs_review       -> waiting on the Telegram approval; do nothing
    approved           -> upload flyer to catbox once, write the full cadence
                          schedule into posts_queue.json (captions rotate across
                          slots, one entry per platform) -> mark queued
    approved_own       -> same, but with the venue's own caption from the
                          Captions column in place of the drafted set (the
                          bot's "Use my own" button on the review message)
    queued            -> done; never double-queued (pending entries for an event
                          are replaced if it's ever re-approved)
Nothing is ever posted without a human tapping Approve in Telegram.

Cadence (Standard), anchored to weeks-before-event. If an event is created late,
it simply starts at whichever bucket applies:
    4+ weeks out : 3 posts / week
    3 weeks      : 3 posts
    2 weeks      : 5 posts
    week of      : every remaining day (incl. day-of)
Aggressive : identical to Standard for the lead-up weeks; only the WEEK OF the
             event doubles to 2 posts/day (morning + evening).
Light      : 1/wk far out, 2 the week before, every-other-day the week of.
Off / no flyer / no price / no description / past / cancelled / completed: skipped.

Times are Pacific. Each scheduled slot becomes one Instagram + one Facebook
queue entry (matching the existing pipeline).

Usage:
    MONDAY_API_KEY=xxx  python code/cadence_engine.py            # print preview
    MONDAY_API_KEY=xxx  python code/cadence_engine.py --write    # + save to docs/
    python code/cadence_engine.py --selftest                     # offline math test
"""

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from monday_api import MondayError, monday_query  # noqa: E402

# The cadence below is per-event and cannot see the other eleven events on the
# board. Summed, it produced 20-36 posts a day, and our own reach data says a
# post in that range reaches ~148 people against ~288 in the 3-5/day band. The
# cap is the one place that adds every event up; see code/cap_queue.py.
from cap_queue import DEFAULT_CAP as DAILY_SLOT_CAP, STORY_CAP, apply_cap, apply_story_cap  # noqa: E402
# Two engine runs dispatched seconds apart start from the same commit and each
# queue the same slots under fresh ids; the id-merge keeps both. Collapsing by
# natural key before every save (and again in the merge driver) is what makes
# that harmless. One rule, defined once, in code/merge_queue.py.
from merge_queue import dedupe_pending  # noqa: E402

BOARD_ID = "18414182966"
LOCAL_TZ = ZoneInfo("America/Los_Angeles")
REPO_ROOT = Path(__file__).resolve().parent.parent
PREVIEW_PATH = REPO_ROOT / "docs" / "cadence_preview.md"

# Live board column ids
COL_DATE           = "date_mm3h56jc"
COL_PHASE          = "color_mm3hz990"
COL_DESC           = "long_text_mm4nvacq"
COL_PRICE          = "text_mm4nazaw"
COL_FLYER          = "file_mm4nnwtq"
COL_CADENCE        = "color_mm4nsvqh"
COL_CAPTIONS       = "long_text_mm4wcfk4"   # AI caption variants (JSON array)
COL_CAPTION_STATUS = "text_mm4wk4kr"        # ""/needs_review/approved/approved_own/queued/regenerate
COL_CREATED_BY     = "text_mm4wnp8g"        # Telegram chat id of the event's creator
COL_LANGUAGE       = "dropdown_mm4z9x97"    # Caption Language: English/Spanish/Bilingual (empty = English)
COL_CAMPAIGN_NOTES = "long_text_mm52r831"   # performer stories/context from the bot's /update flow
COL_CAPTION_FEEDBACK = "long_text_mm53rtrx" # one-shot revision notes from the Redraft prompt (cleared after use)
COL_AGE            = "color_mm4p6jsr"       # Age restriction: All Ages / 18+ / 21+ / 18+ until 11pm

HIDDEN_PHASES = {"Cancelled", "Completed"}
# Caption roles: "general" rotates through the lead-up weeks, "week" posts in
# the final WEEK_ROLE_DAYS days, "day" posts the day of (Pedro, 2026-10-27:
# the week-of and day-of posts should read differently from the campaign).
CAPTION_ROLES = ("general", "week", "day")
WEEK_ROLE_DAYS = 6
# Off by default (Pedro, 2026-10-27: "not for every event just yet"). Flip to
# True to have every new draft carry week/day captions; the Vida Amore Nov 21
# set was drafted with roles and keeps them. With it off the engine drafts the
# 4 general captions it always did, and assign_captions() rotates them as before.
ROLE_CAPTIONS = False
PLATFORMS = ["instagram", "facebook"]

# Pacific time-of-day slots
SLOTS = {"morning": (11, 0), "afternoon": (15, 0), "evening": (19, 0)}

# ---------- Tiers ----------
#
# The board's Cadence column picks one of these. A tier is a TOTAL budget of
# feed posts for the whole run-up, written as the days before the event that
# each post lands on — not a rate per week.
#
# Why a fixed ladder instead of "N posts a week":
#
# A rate compounds. The old model said 3 posts/week at four weeks out, 5 at two
# weeks, then EVERY REMAINING DAY the week of, which for a single event reads
# reasonable and across twelve events produced 20-36 posts a day. A ladder
# cannot do that: eight entries is eight entries however many events are live.
#
# The shape is back-loaded on purpose. Nobody buys a ticket three weeks out for
# a Tuesday bar night; the posts that fill a room are the ones in the last few
# days. The first post exists to plant the date, and the last one exists to
# convert it. Marquee runs a month (Pedro's spec, 2026-09-25): 1 post in each of
# weeks 4 and 3 out, 2 in week 2 out, 3 the week of; the stories (STORY_RUNGS)
# carry the rest of the frequency.
#
# Every-week nights get an empty ladder deliberately. Karaoke was taking 18
# posts for one night and the heels class 32. People do not learn that karaoke
# is Wednesday from the eleventh flyer — they learn it from it being Wednesday
# every week. Those nights live in the Monday "this week" post and in stories.
TIERS = {
    "marquee":    {"days_before": [24, 17, 12, 8, 5, 3, 0]},     # 7 posts
    "one-time":   {"days_before": [24, 10, 3, 0]},               # 4 posts: 1 · 0 · 1 · 2
    "every week": {"days_before": []},                           # 0 posts
    # A NEW weekly night. "Every week" assumes people already know the night
    # exists; a new one has no habit behind it yet, so for its first
    # LAUNCH_WEEKS weeks it gets three feed posts a week — the lineup three
    # days out, the drink special / deal the day before, "tonight" the
    # morning of — and then falls back to Every week on its own (see
    # apply_launch_window). Explicit slots: a launch night's rhythm is the
    # same every week, so it doesn't alternate like a one-off's ladder.
    "launch":     {"days_before": [3, 1, 0],                     # 3 posts / week
                   "slots": ["evening", "evening", "morning"]},
}

LAUNCH_WEEKS = 6
# Launch captions are drafted fresh each week, late enough that the Monday
# check-in (guest DJ, flavor of the week) has had a chance to come back.
LAUNCH_DRAFT_DAYS = 3

# ---------- Stories ----------
#
# Stories carry no caption and need no approval: the flyer is the story. They
# sit outside the feed's daily cap (a different tray; they don't bury feed
# posts), which is what lets every-week nights show up on their own night
# without undoing the cap. (days_before, slot) rungs per tier. Every tier gets
# an 11 AM story the morning of the event.
STORY_RUNGS = {
    # 2 stories in each of weeks 4, 3 and 2 out, 4 the week of = 10.
    # Day-of is one morning story + the evening feed post; the afternoon
    # story was dropped 2026-10-27 (Pedro: three items for one night on the
    # calendar read as too much).
    "marquee":    [(26, "morning"), (22, "morning"), (19, "morning"), (15, "morning"),
                   (11, "morning"), (9, "morning"),
                   (4, "morning"), (2, "morning"), (1, "morning"),
                   (0, "morning")],
    # 1 · 2 · 3 · 4 per week, weeks 4 out through the week of = 10
    "one-time":   [(26, "morning"), (19, "morning"), (15, "morning"),
                   (12, "morning"), (9, "morning"), (7, "morning"),
                   (5, "morning"), (2, "morning"), (1, "morning"), (0, "morning")],
    # Once a week (Pedro, 2026-10-26): the day-of story and nothing else. The
    # cap (cap_queue.WEEKLY_ONCE_TIERS) enforces the same rule on anything
    # already queued.
    "every week": [(0, "morning")],
    "launch":     [(2, "morning"), (1, "morning"), (0, "afternoon"), (0, "evening")],
}
# Far enough to cover the whole marquee month, so every story is visible in
# the Post Manager as soon as the event is on the board.
STORY_LOOKAHEAD_DAYS = 30
STORY_W, STORY_H = 1080, 1920

# The live board still carries the original labels. Until they are renamed in
# Monday's UI these keep working, so nothing silently stops posting the day
# this ships. Mapped conservatively: no event gets MORE than it used to.
LEGACY_TIERS = {
    # The board's original labels, kept working so a relabel and a deploy never
    # have to happen in the same minute. Mapped so no event gets MORE than it
    # used to.
    "aggressive": "marquee",
    "standard":   "marquee",
    "light":      "one-time",
    # "Big show" was this tier's working name for about a day before the
    # venue's own word won. Anything still carrying it keeps resolving.
    "big show":   "marquee",
}


def resolve_tier(label):
    """Board label -> tier name, or None if it is not one we schedule.

    Accepts the new tier names and the legacy cadence names alike, so the
    board can be relabelled at leisure rather than in lockstep with a deploy.
    """
    if not label:
        return None
    key = " ".join(str(label).strip().lower().split())
    if key in TIERS:
        return key
    return LEGACY_TIERS.get(key)


def fetch_events():
    cursor, items = None, []
    while True:
        data = monday_query(
            """
            query($boardId: ID!, $cursor: String) {
              boards(ids: [$boardId]) {
                items_page(limit: 100, cursor: $cursor) {
                  cursor
                  items {
                    id name
                    column_values {
                      id type text value
                      ... on StatusValue { label index }
                      ... on DateValue { date time }
                      ... on LongTextValue { text }
                    }
                  }
                }
              }
            }
            """,
            {"boardId": BOARD_ID, "cursor": cursor},
        )
        page = data["boards"][0]["items_page"]
        items.extend(page["items"])
        cursor = page.get("cursor")
        if not cursor:
            break
    return [parse_item(it) for it in items]


def parse_item(item):
    cv = {c["id"]: c for c in item.get("column_values", [])}

    def txt(cid):
        c = cv.get(cid)
        if not c:
            return None
        if c.get("type") == "long_text":
            try:
                v = json.loads(c.get("value") or "null")
                if isinstance(v, dict):
                    return (v.get("text") or "").strip() or None
            except (json.JSONDecodeError, TypeError):
                pass
        return (c.get("text") or "").strip() or None

    date_c  = cv.get(COL_DATE) or {}
    flyer_c = cv.get(COL_FLYER) or {}
    phase_c = cv.get(COL_PHASE) or {}
    cad_c   = cv.get(COL_CADENCE) or {}

    files = []
    raw = flyer_c.get("value")
    if raw:
        try:
            v = json.loads(raw)
            if isinstance(v, dict) and isinstance(v.get("files"), list):
                files = v["files"]
        except (json.JSONDecodeError, TypeError):
            pass

    flyer_assets = [f.get("assetId") or f.get("asset_id") for f in files]
    flyer_assets = [a for a in flyer_assets if a]
    flyer_asset_id = flyer_assets[0] if flyer_assets else None

    lang_c = cv.get(COL_LANGUAGE) or {}
    language = (lang_c.get("text") or "").strip().lower() or "english"
    age_c = cv.get(COL_AGE) or {}
    age = (age_c.get("label") or age_c.get("text") or "").strip() or None

    return {
        "id": item["id"],
        "name": (item.get("name") or "").strip() or None,
        "date": date_c.get("date"),
        "phase": phase_c.get("label"),
        "cadence": (cad_c.get("label") or "").strip().lower() or None,
        "description": txt(COL_DESC),
        "price": txt(COL_PRICE),
        "has_flyer": len(files) > 0,
        "flyer_asset_id": flyer_asset_id,
        "captions_json": txt(COL_CAPTIONS),
        "campaign_notes": txt(COL_CAMPAIGN_NOTES),
        "caption_feedback": (txt(COL_CAPTION_FEEDBACK) or "").strip() or None,
        "caption_status": (txt(COL_CAPTION_STATUS) or "").strip().lower(),
        "created_by": (txt(COL_CREATED_BY) or "").strip() or None,
        "flyer_assets": flyer_assets,
        "language": language,
        "age": age,
    }


def _night_key(name):
    return " ".join((name or "").lower().split())


def apply_launch_window(events):
    """A Launch night runs its launch schedule for LAUNCH_WEEKS weeks, counted
    from its first Launch-labelled date, then is treated as Every week. The
    board only needs "Launch" set once; nobody has to remember to switch it
    back. Mutates each event's cadence in place."""
    starts = {}
    for e in events:
        if e["cadence"] == "launch" and e["date"]:
            k = _night_key(e["name"])
            starts[k] = min(starts.get(k, e["date"]), e["date"])
    for e in events:
        if e["cadence"] == "launch" and e["date"]:
            start = dt.date.fromisoformat(starts[_night_key(e["name"])])
            if dt.date.fromisoformat(e["date"]) >= start + dt.timedelta(weeks=LAUNCH_WEEKS):
                e["cadence"] = "every week"


# ---------- Eligibility ----------
def eligibility(e, today):
    reasons = []
    if not e["date"]:
        reasons.append("no date")
    else:
        try:
            if dt.date.fromisoformat(e["date"]) < today:
                reasons.append("date in the past")
        except ValueError:
            reasons.append("bad date")
    if e["phase"] in HIDDEN_PHASES:
        reasons.append(f"phase = {e['phase']}")
    cad = e["cadence"]
    tier = resolve_tier(cad)
    if not cad:
        reasons.append("no cadence set")
    elif cad == "off":
        reasons.append("cadence = Off")
    elif not tier:
        reasons.append(f"unknown cadence '{cad}'")
    elif not TIERS[tier]["days_before"]:
        # Not an error: an every-week night is meant to ride the Monday
        # round-up post and stories rather than run its own campaign.
        reasons.append(f"tier '{tier}' — covered by the weekly round-up")
    if not e["has_flyer"]:
        reasons.append("no flyer")
    if not e["price"]:
        reasons.append("no price")
    if not e["description"]:
        reasons.append("no description")
    if not e.get("age"):
        # Every event post states the age (see "Age ground truth" below), so a
        # campaign is not drafted until the board says what it is.
        reasons.append("no age set")
    return reasons


# ---------- Schedule math ----------
def schedule_for(event_date, cadence, today):
    """Return a sorted list of (date, slot_name) for one event's tier.

    Walks the tier's ladder of days-before-the-event and keeps the ones that
    have not already passed, so an event added late simply starts partway down
    its ladder instead of trying to post into last week.

    Slots alternate evening/morning for feed variety, except day-of, which is
    always evening: the post that says "tonight" should land while people are
    deciding what to do with their evening, and 19:00-20:00 is where our
    followers-online curve peaks.
    """
    tier = resolve_tier(cadence)
    if not tier:
        return []

    picks = []
    fixed = TIERS[tier].get("slots")
    for i, offset in enumerate(TIERS[tier]["days_before"]):
        d = event_date - dt.timedelta(days=offset)
        if d < today:
            continue  # ladder rung already in the past
        if fixed:
            slot = fixed[i]
        else:
            slot = "evening" if offset == 0 else ("evening" if i % 2 == 0 else "morning")
        picks.append((d, slot))

    seen, out = set(), []
    for d, s in sorted(picks, key=lambda x: (x[0], SLOTS[x[1]])):
        if (d, s) in seen:
            continue
        seen.add((d, s))
        out.append((d, s))
    return out


def to_local_dt(d, slot):
    h, m = SLOTS[slot]
    return dt.datetime(d.year, d.month, d.day, h, m, tzinfo=LOCAL_TZ)


def fmt_dt(x):
    # Portable (no platform-specific %-d / %-I): "Sat Jul 18, 7:00 PM"
    return x.strftime("%a %b ") + str(x.day) + ", " + x.strftime("%I:%M %p").lstrip("0")


# ---------- Live layer: Monday writes, caption drafting, Telegram, queueing ----------
def envvar(name):
    return (os.environ.get(name) or "").strip()


def monday_set_text(item_id, column_id, value):
    monday_query(
        "mutation($b: ID!, $i: ID!, $c: String!, $v: String!) {"
        " change_simple_column_value(board_id: $b, item_id: $i, column_id: $c, value: $v) { id } }",
        {"b": BOARD_ID, "i": item_id, "c": column_id, "v": value},
    )


def monday_set_long_text(item_id, column_id, text):
    monday_query(
        "mutation($b: ID!, $i: ID!, $c: String!, $v: JSON!) {"
        " change_column_value(board_id: $b, item_id: $i, column_id: $c, value: $v) { id } }",
        {"b": BOARD_ID, "i": item_id, "c": column_id, "v": json.dumps({"text": text})},
    )


# ---------- Weekday ground truth ----------
# The model never decides the weekday: code computes it, injects it, and
# corrects any slip in the finished captions.
WEEKDAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEKDAYS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def event_weekday(date_iso):
    try:
        i = dt.date.fromisoformat(date_iso).weekday()
        return WEEKDAYS_EN[i], WEEKDAYS_ES[i]
    except (ValueError, TypeError):
        return None, None


def fix_weekdays(text, date_iso):
    en, es = event_weekday(date_iso)
    if not en:
        return text
    import re
    for i, w in enumerate(WEEKDAYS_EN):
        if w != en:
            text = re.sub(r"\b" + w + r"\b", en, text)
    for i, w in enumerate(WEEKDAYS_ES):
        if w != es:
            text = re.sub(w, es, text)
            text = re.sub(w.capitalize(), es.capitalize(), text)
    return text


# ---------- Age ground truth ----------
# Same rule as the weekday: the model does not decide whether the age shows up.
# Until 2026-12-29 the engine never read the board's Age column, so the
# prompt's "an age line if age is given" never fired, and a caption carried
# the age only when the model happened to lift it from the description or the
# flyer. Paint your own Canterito (21+) went out with no age on any variant.
# Every event post states the age (owner's call, 2026-12-29: it is public), so
# code reads the column, hands it to the model, and stamps the line onto any
# caption that still comes back without it.
AGE_LINES = {
    "all ages": "👪 All Ages",
    "18+": "🔞 18+",
    "21+": "🔞 21+",
    "18+ until 11pm": "🔞 18+ until 11PM",
}
# What counts as a caption already saying it, per board label.
_AGE_SAID = {
    "all ages": r"all[\s-]*ages|todas las edades",
    "18+": r"(?<!\d)18\s*\+",
    "21+": r"(?<!\d)21\s*\+",
    "18+ until 11pm": r"(?<!\d)18\s*\+[^\n]{0,24}11\s*(?::00)?\s*p\.?\s*m",
}
_ANY_AGE = r"(?<!\d)(?:18|21)\s*\+|all[\s-]*ages|todas las edades"
# What may sit beside the age on a line that is still nothing but an age.
_AGE_ONLY_REST = r"(?:[\W_]|only|until|after|ages?|11\s*(?::00)?\s*p\.?\s*m\.?)*"


def _age_key(age):
    return " ".join(str(age or "").strip().lower().split())


def age_line(age):
    """Board Age label -> the line a caption carries, or None when unset."""
    key = _age_key(age)
    if not key:
        return None
    return AGE_LINES.get(key) or f"Ages: {str(age).strip()}"


# Words that make a second age about the bar, not the door: "18+ to party,
# 21+ to drink" is true and stays as written.
_AGE_DRINK = r"drink|\bbar\b|alcohol|cocktail|booze|liquor|wristband|beber|tomar|bebida|trago"
_AGE_SPLIT = r"\s*(?:until|till?|hasta|after|before|despu[eé]s)\b"


def _door_ages(text, wrong, keep_split=False):
    """Spans where a caption gives `wrong` ("18" or "21") as the age to get in."""
    import re
    spans = []
    for m in re.finditer(r"(?<!\d)" + wrong + r"\s*\+", text):
        start = text.rfind("\n", 0, m.start()) + 1
        end = text.find("\n", m.end())
        end = len(text) if end < 0 else end
        before = text[max(start, m.start() - 18):m.start()]
        after = text[m.end():min(end, m.end() + 16)]
        if re.search(_AGE_DRINK, before + " | " + after, re.I):
            continue
        if not keep_split and re.match(_AGE_SPLIT, after, re.I):
            continue
        spans.append(m.span())
    return spans


def fix_wrong_age(text, age):
    """An 18+ night never says "this is 21+ only", nor a 21+ night "18+ welcome".

    The Hour of Slay and Judgment (18+ on the board) was drafted before the
    engine read the Age column: the model guessed 21+ and wrote it into the
    sentences as well as the info line. Stamping the right line under a
    sentence that says the opposite would be worse than either. Only the two
    plain door ages are swapped; an age that is about drinking is left alone."""
    key = _age_key(age)
    if key not in ("18+", "21+") or not text:
        return text
    for a, b in reversed(_door_ages(text, "21" if key == "18+" else "18")):
        text = text[:a] + key + text[b:]
    return text


def age_conflicts(text, age):
    """Door ages a caption still gives that are not the board's — for the log."""
    others = {"18+": ["21"], "21+": ["18"], "all ages": ["18", "21"]}.get(_age_key(age), [])
    return [w + "+" for w in others if _door_ages(text or "", w, keep_split=True)]


def ensure_age_line(text, age):
    """Make sure a caption states the event's age, and no other.

    A caption that already says it is returned untouched. A line that is
    nothing but an age and says a DIFFERENT one (the board changed after the
    draft) is replaced. Otherwise the line goes into the info block, right
    above the hashtags — date, place, price, age, hashtags."""
    import re
    line = age_line(age)
    if not line or not (text or "").strip():
        return text
    text = fix_wrong_age(text, age)
    said = _AGE_SAID.get(_age_key(age)) or re.escape(str(age).strip())
    if re.search(said, text, re.I):
        return text

    lines = text.split("\n")
    for i, l in enumerate(lines):
        s = l.strip()
        # Only a line that is purely an age ("🔞 18+", "18+ until 11PM"). A
        # line that says more ("21+ to drink", "$20 cover • 21+") is left be.
        if (len(s) <= 40 and re.search(_ANY_AGE, s, re.I)
                and re.fullmatch(_AGE_ONLY_REST, re.sub(_ANY_AGE, "", s, flags=re.I), re.I)):
            lines[i] = line
            return "\n".join(lines)

    end = len(lines)
    while end > 0 and not lines[end - 1].strip():
        end -= 1
    first_tag = end
    while first_tag > 0 and lines[first_tag - 1].lstrip().startswith("#"):
        first_tag -= 1
    if first_tag < end:
        # Trailing hashtag line(s): the age sits directly above them, and above
        # any blank line that separates them from the rest of the info block.
        at = first_tag
        while at > 0 and not lines[at - 1].strip():
            at -= 1
        lines.insert(at, line)
    else:
        lines.insert(end, line)
    return "\n".join(lines)


def stamp_age_lines(posts, events):
    """Every pending feed post of a board event states that event's age.

    Catches what the draft-time stamp cannot: campaigns queued before the
    engine read the Age column, captions edited by hand in the Post Manager,
    and an Age changed on the board after the campaign was queued. Posted
    entries are history and stay as they went out; stories carry no caption
    (the age has to be on the flyer itself); posts with no board event are
    left alone. Mutates in place, returns the number of captions changed."""
    ages = {e["id"]: e.get("age") for e in events}
    changed = 0
    for p in posts:
        if p.get("status") != "pending" or p.get("format") == "story" or not p.get("caption"):
            continue
        age = ages.get(p.get("monday_event_id"))
        fixed = ensure_age_line(p["caption"], age)
        if fixed != p["caption"]:
            p["caption"] = fixed
            changed += 1
        left = age_conflicts(fixed, age)
        if left:
            print(f"  WARNING age: post {p.get('id')} still says {', '.join(left)} "
                  f"but the board says {age} - check that caption")
    return changed


# ---------- Grounding: caption history + runbooks (local repo files) ----------
def _name_tokens(name):
    import re
    return [t for t in re.split(r"[^a-záéíóúñü]+", (name or "").lower()) if len(t) >= 4]


def caption_history(name, limit=3):
    tokens = _name_tokens(name)
    if not tokens:
        return []
    try:
        posts = json.loads((REPO_ROOT / "posts_queue.json").read_text(encoding="utf-8")).get("posts", [])
    except (OSError, json.JSONDecodeError):
        return []
    out, seen = [], set()
    for p in reversed(posts):
        cap = p.get("caption") or ""
        if not cap or cap in seen:
            continue
        hay = ((p.get("campaign") or "") + " " + cap[:160]).lower()
        if any(t in hay for t in tokens):
            out.append(cap)
            seen.add(cap)
            if len(out) >= limit:
                break
    return out


def find_runbook(name):
    tokens = _name_tokens(name)
    rb_dir = REPO_ROOT / "runbooks"
    if not tokens or not rb_dir.is_dir():
        return None
    for f in sorted(rb_dir.glob("*.md")):
        if any(t in f.name.lower() for t in tokens):
            return f.read_text(encoding="utf-8")[:3000]
    return None


def flyer_images_b64(e, cap=4):
    """Download the event's flyer files from Monday, return base64 strings for vision."""
    import base64
    out = []
    for asset_id in (e.get("flyer_assets") or [])[:cap]:
        try:
            data = monday_query(
                "query($ids: [ID!]!) { assets(ids: $ids) { id public_url url } }",
                {"ids": [str(asset_id)]},
            )
            a = (data.get("assets") or [None])[0]
            url = a and (a.get("public_url") or a.get("url"))
            if not url:
                continue
            with urllib.request.urlopen(url, timeout=60) as r:
                out.append(base64.b64encode(r.read()).decode())
        except Exception as ex:
            print(f"  flyer image fetch failed ({asset_id}): {ex}")
    return out


def caption_system(language, weekday_en, weekday_es):
    lang = {
        "spanish": "Write captions in SPANISH only.",
        "bilingual": "Write captions BILINGUAL — natural Spanglish, lead English, weave Spanish in.",
    }.get(language, "Write captions in ENGLISH, with at most an occasional Spanish word where it lands naturally.")
    weekday = (
        f"\n- The event is on {weekday_en} (Spanish: {weekday_es}). If you mention a weekday, "
        "it MUST be that one — never any other." if weekday_en else ""
    )
    roles = (
        ' "general" captions rotate through the weeks before; "week" posts in the final week '
        '(this Saturday / este sabado, countdown, reserve your table); "day" posts the day of '
        '(tonight / esta noche, short and urgent, doors and show time up top).'
        if ROLE_CAPTIONS else "")
    role_key = ', "role": "general" | "week" | "day"' if ROLE_CAPTIONS else ""
    return f"""You are the social media copywriter for Azucar — a Latinx bar, restaurant, and live venue at Out & About in Pasco, WA.

Voice: FOMO-driven, fun, energetic, sensorial. Full campaign captions like the venue's past hits — a hook that stops the scroll, a body that builds the night (who, what sounds, what it feels like, why you can't miss it), then the info block. Emojis welcome. Short punchy lines inside a longer caption (~150-220 words). Never corporate, never "Join us for".

{lang}

GROUNDING — hard rules:
- Use ONLY performer names, hosts, times, and facts that appear in the event details, the flyer image(s), the past captions, or the runbook provided. NEVER invent names, guests, specials, or details. If you don't know who's performing, hype the night without naming anyone.{weekday}
- NEVER use the words "nightclub", "queer", or "gay" (positioning constraints). Say "Latinx" when referencing community.
- Don't name the room inside the venue (Main Floor, Ranchero Room, Lounge, Patio) unless the event details make the room the point. Say "Azucar", or "la pista" for the dance floor.
- Every caption ends with, on separate lines: a date/time line, "📍 Azucar at Out & About — 327 W Lewis St, Pasco WA", a price line, an age line, then 6-10 hashtags including #AzucarPasco and #OutAndAbout. The age line is REQUIRED on every caption whenever the event details give an Age: write exactly that age and never guess a different one — "🔞 21+", "🔞 18+", "🔞 18+ until 11PM" or "👪 All Ages".

Output ONLY a JSON array of objects, each {{"flyer": <image number, 1-based>{role_key}, "caption": "<caption text>"}}.{roles} No preamble, no code fences."""


def draft_captions(e, n=4):
    key = envvar("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")

    weekday_en, weekday_es = event_weekday(e["date"])
    history = caption_history(e["name"])
    runbook = find_runbook(e["name"])
    images = flyer_images_b64(e, cap=8)

    if len(images) > 1:
        n = min(12, max(7, len(images) + 5)) if ROLE_CAPTIONS else min(10, max(4, len(images) + 2))
        user = (
            f"This event has {len(images)} flyer images attached, in order (image 1 = first). "
            "CURATE the campaign — study each image and decide what it is: a full-cast/hero flyer, "
            "an individual performer spotlight, or a variant.\n"
            f"Draft ~{n} captions, each PAIRED to the image it belongs with:\n"
            "- For the hero/full-cast flyer: 2-3 campaign captions (hype announcement, vibe/sensory, info-forward).\n"
            "- For each individual performer flyer: ONE spotlight caption about THAT performer "
            "(their name is on the artwork; use the campaign notes for their story — debut, birthday, hosting, etc.).\n"
            "- COVERAGE IS MANDATORY: every distinct performer image MUST appear as some caption's flyer. "
            "Never pair more than 3 captions with the hero image.\n"
            + (("- Then TWO captions with role \"week\" (final week: this Saturday / este sabado, countdown, reserve a table) "
                "and ONE with role \"day\" (tonight / esta noche, short and urgent, doors time first), all paired with the hero image. "
                "Every other caption has role \"general\".\n"
                "- Order the array: hero captions first, then spotlights, then week, then day.\n")
               if ROLE_CAPTIONS else "- Order the array: hero captions first, then spotlights.\n") +
            "Every caption must stand alone and still end with the full info block.\n\n"
        )
    elif resolve_tier(e.get("cadence")) == "launch":
        n = 3
        user = (
            "This is a NEW weekly night in its launch weeks. Draft exactly 3 captions for THIS week, "
            "in posting order — they go out 3 days before, the day before, and the morning of:\n"
            "1) The lineup: who's on the decks / stage this week (use the campaign notes).\n"
            "2) The reason to come: the drink special, flavor of the week, door deal.\n"
            "3) Tonight: short and urgent — doors time and the deal.\n"
            "Keep the night's name front and center so it sticks as a weekly habit. "
            "Pair every caption with image 1.\n\n"
        )
    elif ROLE_CAPTIONS:
        n = 6
        user = (
            "Draft 6 distinct captions for this event's multi-week posting campaign, each with a role:\n"
            '- 3 with role "general" (hype announcement, vibe/sensory, community/come-as-you-are). '
            "They rotate across the weeks before, so each must stand alone.\n"
            '- 2 with role "week": they post in the final week. It is THIS week / este sabado -- countdown '
            "energy, reserve your table, who you're bringing. Make the two different from each other.\n"
            '- 1 with role "day": it posts the day of. Tonight / esta noche -- short and urgent, doors and '
            "show time up top, one reason to get there, no long build-up.\n"
            "Pair every caption with image 1.\n\n"
        )
    else:
        user = (
            f"Draft {n} distinct captions for this event's multi-week posting campaign. Angles: "
            "1) hype announcement, 2) vibe/sensory, 3) community/come-as-you-are, 4) info-forward. "
            "They rotate across many days, so each must stand alone. Pair every caption with image 1.\n\n"
        )
    user += (
        f"Event: {e['name']}\nDate: {e['date']}" + (f" ({weekday_en})" if weekday_en else "") + "\n"
        f"Description: {e['description']}\nPrice: {e['price']}\n"
        f"Age: {e.get('age') or '(not set)'}"
    )
    if e.get("campaign_notes"):
        user += ("\n\nCampaign notes from the venue (REAL facts about the performers/night — "
                 f"feature them in the matching captions):\n{e['campaign_notes'][:1500]}")
    if e.get("caption_feedback"):
        prev = load_captions_file(e["id"]) or []
        if prev:
            user += "\n\nPREVIOUS captions (the venue mostly liked these — revise, don't start over):\n"
            user += "\n\n".join(f"[{i+1}] (flyer {c.get('flyer')}) {c['caption'][:600]}"
                                for i, c in enumerate(prev[:10]))
        user += ("\n\nREVISION REQUEST from the venue — apply this to the set: "
                 f"{e['caption_feedback'][:800]}")
    if history:
        user += "\n\nPast captions for this show (match their voice and their FACTS — hosts and names in them are real):\n"
        user += "\n\n".join(f"[{i+1}] {h[:900]}" for i, h in enumerate(history))
    if runbook:
        user += f"\n\nRunbook for this recurring show (canonical facts — hosts, times, rituals):\n{runbook}"
    if images:
        user += "\n\nThe flyer image(s) are attached in order — read them: lineup names, times, and themes on the artwork are real and usable."

    images_content = [{"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b}} for b in images]

    caps, text = [], ""
    for attempt in (1, 2):
        prompt = user if attempt == 1 else (user +
            '\n\nIMPORTANT: Your previous reply was not machine-readable. Respond with '
            'NOTHING except the JSON array of {"flyer": <image number>, "caption": "..."} objects.')
        # Up to 10 long paired captions ≈ well past the old 3500-token budget —
        # a short cap truncates the JSON mid-array and the parse dies.
        body = {"model": "claude-sonnet-5", "max_tokens": 12000,
                "system": caption_system(e.get("language"), weekday_en, weekday_es),
                "messages": [{"role": "user", "content": images_content + [{"type": "text", "text": prompt}]}]}
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.loads(r.read())
        # The model may emit a thinking block before the text block — join text blocks only.
        text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text").strip()
        if not text:
            raise RuntimeError(f"no text block in model response: {json.dumps(data)[:300]}")
        if data.get("stop_reason") == "max_tokens":
            print("  (model hit max_tokens — the last caption is truncated and gets dropped)")
        caps = parse_caption_array(text, images, e["date"])
        if caps:
            break
        # Log what the model actually said so the run log diagnoses itself.
        print(f"  model output had no caption array (attempt {attempt}); it began: {text[:300]!r}")
    if not caps:
        raise RuntimeError(f"model returned no captions after retry; output began: {text[:200]!r}")
    # The model is asked for the age line; code makes sure it is there, so the
    # set that goes to Telegram for approval already reads the way it will post.
    for c in caps:
        c["caption"] = ensure_age_line(c["caption"], e.get("age"))
    return caps[:n]


def parse_caption_array(text, images, date_iso):
    """Pull the caption array out of the model's reply. Returns [] when there's
    no array at all (e.g. the model replied in prose) — caller retries."""
    start, end = text.find("["), text.rfind("]")
    if start == -1:
        return []
    # strict=False: captions carry the info block on its own lines, and the model
    # often emits those line breaks raw instead of as \n. Strict JSON rejects a
    # control character inside a string, which used to kill the whole array —
    # and the salvage below with it, since it failed on the very first object.
    try:
        raw = json.loads(text[start:end + 1], strict=False) if end > start else []
    except json.JSONDecodeError:
        raw = []
    if not raw:
        # Truncated/malformed: salvage every complete {...} object after the bracket.
        # Skip past a broken one rather than giving up on the rest of the array.
        raw, dec, i = [], json.JSONDecoder(strict=False), text.find("{", start)
        while i != -1:
            try:
                obj, obj_end = dec.raw_decode(text, i)
            except json.JSONDecodeError:
                i = text.find("{", i + 1)
                continue
            if isinstance(obj, dict):
                raw.append(obj)
            i = text.find("{", obj_end)
        if raw:
            print(f"  (salvaged {len(raw)} caption object(s) from malformed model output)")
    # Normalize to paired dicts: {"flyer": 1-based index or None, "caption": str}.
    caps = []
    for item in raw:
        if isinstance(item, dict) and str(item.get("caption") or "").strip():
            fl = item.get("flyer")
            fl = int(fl) if isinstance(fl, (int, float, str)) and str(fl).isdigit() else None
            if fl is not None and images:
                fl = max(1, min(fl, len(images)))
            role = str(item.get("role") or "general").strip().lower()
            caps.append({"flyer": fl, "role": role if role in CAPTION_ROLES else "general",
                         "caption": fix_weekdays(str(item["caption"]).strip(), date_iso)})
        elif isinstance(item, str) and item.strip():
            caps.append({"flyer": None, "role": "general", "caption": fix_weekdays(item.strip(), date_iso)})
    return caps


def tg_call(method, payload):
    token = envvar("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN not set")
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=json.dumps(payload).encode(), headers={"content-type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def chat_for(e):
    """DM the event's creator; hand-made Monday events fall back to the default chat."""
    return e.get("created_by") or envvar("TELEGRAM_CHAT_ID")


def review_keyboard(item_id):
    """Buttons under the drafted set. The callback data is what the intake bot
    matches (cap:approve / cap:regen / cap:own, then the item id) — the bot has
    to know a button before the engine may send it."""
    return {"inline_keyboard": [
        [{"text": "✅ Approve", "callback_data": f"cap:approve:{item_id}"},
         {"text": "✏️ Redraft", "callback_data": f"cap:regen:{item_id}"}],
        [{"text": "✍️ Use my own caption", "callback_data": f"cap:own:{item_id}"}],
    ]}


def approved_captions(status, file_caps, column_json):
    """The captions an approved event posts with -> (captions, is_own).

    approved      the drafted set: the repo file (full, paired with flyers),
                  else the Captions column (bot intake: plain strings).
    approved_own  the venue's own caption, which the bot wrote to the Captions
                  column. The drafted set in the repo file is ignored — it is
                  what they turned down. Returned in the file's paired shape so
                  the caller can save it over that set."""
    if status == "approved_own":
        return [{"caption": c} for c in parse_captions(column_json)], True
    return (file_caps or parse_captions(column_json)), False


def notify_captions_review(e, captions):
    """Telegram caps messages at 4096 chars — a 10-caption curated set is far
    bigger, so captions go out in batches and the buttons ride the last message."""
    chat = chat_for(e)
    tg_call("sendMessage", {"chat_id": chat, "text":
            f"📣 Captions ready — {e['name']} ({e['date']}, "
            f"{(e['cadence'] or '?').capitalize()} cadence) — {len(captions)} variants incoming:"})
    buf = ""
    labels = {"week": " · semana del show", "day": " · día del show"}
    for i, c in enumerate(captions, 1):
        text = _caption_text(c)
        short = text if len(text) <= 900 else text[:900] + "…"
        block = f"— Variant {i}{labels.get(_role_of(c), '')} —\n{short}\n\n"
        if buf and len(buf) + len(block) > 3500:
            tg_call("sendMessage", {"chat_id": chat, "text": buf.rstrip()})
            buf = ""
        buf += block
    if buf:
        tg_call("sendMessage", {"chat_id": chat, "text": buf.rstrip()})
    tg_call("sendMessage", {
        "chat_id": chat,
        "text": "✅ Approve queues the full posting schedule (each caption posts with its matching flyer). ✏️ Redraft asks for fresh takes. ✍️ Use my own caption posts one you paste instead of these.",
        "reply_markup": review_keyboard(e["id"]),
    })


def ask_week_notes(e):
    """Monday check-in for a launch night: the week's specifics make the
    captions. The bot saves a reply to Campaign Notes; no reply just means the
    draft uses general copy for the night."""
    d = dt.date.fromisoformat(e["date"])
    when = d.strftime("%A, %b ") + str(d.day)
    tg_call("sendMessage", {
        "chat_id": chat_for(e),
        "text": (f"🍬 {e['name']} is this {when}.\n\n"
                 "What's special this week? Guest DJ, flavor of the week, drink special, theme — "
                 "anything real we can post about. Captions get drafted "
                 f"{LAUNCH_DRAFT_DAYS} days before and come here for approval as usual.\n\n"
                 "No answer = general captions for the night."),
        "reply_markup": {"inline_keyboard": [[
            {"text": "📝 Add this week's details", "callback_data": f"notes:{e['id']}"},
        ]]},
    })


def download_flyer_files(e, cap=12):
    """Download all of the event's flyer files from Monday; returns local paths."""
    import tempfile
    paths = []
    for idx, asset_id in enumerate((e.get("flyer_assets") or [])[:cap]):
        data = monday_query(
            "query($ids: [ID!]!) { assets(ids: $ids) { id public_url url } }",
            {"ids": [str(asset_id)]},
        )
        a = (data.get("assets") or [None])[0]
        url = a and (a.get("public_url") or a.get("url"))
        if not url:
            continue
        path = Path(tempfile.gettempdir()) / f"cadence_flyer_{e['id']}_{idx}.jpg"
        with urllib.request.urlopen(url, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
        paths.append(str(path))
    if not paths:
        raise RuntimeError(f"no downloadable flyer files for event {e['id']}")
    return paths


def _caption_text(cap):
    return cap["caption"] if isinstance(cap, dict) else cap


def _paired_image(cap, image_urls, i):
    """Curated pairing: a caption drafted for flyer N posts WITH flyer N.
    Legacy string captions (and unpaired ones) rotate through the set."""
    if isinstance(cap, dict) and cap.get("flyer"):
        return image_urls[(int(cap["flyer"]) - 1) % len(image_urls)]
    return image_urls[i % len(image_urls)]


def _role_of(cap):
    return (cap.get("role") if isinstance(cap, dict) else None) or "general"


def assign_captions(captions, days_out_list):
    """One caption per slot, by role. The "day" caption takes the day-of slot,
    "week" captions take the final-week slots (each used once, then the general
    rotation fills in), "general" captions rotate through everything else. A
    set with no roles (legacy / bot intake) rotates exactly as it always did."""
    by = {r: [c for c in captions if _role_of(c) == r] for r in CAPTION_ROLES}
    general = by["general"] or list(captions)
    out, gi, wi = [], 0, 0
    for d in days_out_list:
        if d == 0 and by["day"]:
            out.append(by["day"][0])
        elif 1 <= d <= WEEK_ROLE_DAYS and wi < len(by["week"]):
            out.append(by["week"][wi])
            wi += 1
        else:
            out.append(general[gi % len(general)])
            gi += 1
    return out


def launch_assign(captions, days_out_list):
    """A launch week's three captions are drafted in posting order — lineup,
    the deal, "tonight" — for the slots 3 days out, the day before and the
    morning of. Match them by day rather than by position, so a night created
    late (first slot already gone) still ends on the "tonight" caption instead
    of dropping it. Returns None when the set is not a plain 3-caption launch
    set, and the caller falls back to assign_captions()."""
    if len(captions) != 3 or any(_role_of(c) != "general" for c in captions):
        return None
    return [captions[2] if d == 0 else captions[1] if d == 1 else captions[0] for d in days_out_list]


def enqueue_event(e, captions, now):
    import queue_utils as qu  # sibling module; hosts to catbox + saves the queue

    today = now.astimezone(LOCAL_TZ).date()
    ed = dt.date.fromisoformat(e["date"])
    slots = [(d, s) for (d, s) in schedule_for(ed, e["cadence"], today) if to_local_dt(d, s) >= now]
    if not slots:
        return 0

    # Host every flyer once; posts rotate through them for feed variety.
    # Hosted on our own GitHub Pages (committed by the workflow) — catbox.moe
    # blocks uploads from GitHub's datacenter IPs (412 "Invalid uploader").
    image_urls = [host_image_on_pages(p, e["id"], i)
                  for i, p in enumerate(download_flyer_files(e))]
    queue = qu.load_queue()
    # Replace any pending entries for this event (re-approval refreshes cleanly;
    # already-posted entries are never touched).
    # Hand-pinned entries (cap_queue.is_pinned) are a person's decision, not
    # the engine's — a re-approval keeps them.
    queue["posts"] = [p for p in queue["posts"]
                      if not (p.get("monday_event_id") == e["id"] and p.get("status") == "pending"
                              and not p.get("pinned"))]

    days_out = [(ed - d).days for d, _ in slots]
    assigned = (launch_assign(captions, days_out) if resolve_tier(e["cadence"]) == "launch" else None) \
        or assign_captions(captions, days_out)
    created = now.isoformat()
    campaign = "cadence_" + "".join(ch if ch.isalnum() else "_" for ch in (e["name"] or "").lower()).strip("_")
    for i, (d, s) in enumerate(slots):
        utc = to_local_dt(d, s).astimezone(dt.timezone.utc)
        for platform in PLATFORMS:
            queue["posts"].append({
                "id": qu.new_post_id(utc),
                "platform": platform,
                "scheduled_for_utc": utc.isoformat(),
                "image_url": _paired_image(assigned[i], image_urls, i),
                # Stamped here too: sets approved before the engine read the
                # Age column, and the bot's intake captions, never had it.
                "caption": ensure_age_line(_caption_text(assigned[i]), e.get("age")),
                "status": "pending",
                "created_at": created,
                "posted_at": None,
                "result": None,
                "campaign": campaign,
                "monday_event_id": e["id"],
                "event_date": e["date"],
                "slot": s,
                # Recorded so the daily cap can prefer a big show over a
                # one-off when both are competing for the same day, and so the
                # insights report can compare tiers later.
                "tier": resolve_tier(e["cadence"]),
            })
    # Enforce the global daily cap across EVERY event before saving. This runs
    # here, on the whole queue, rather than inside schedule_for(), because a
    # per-event function has no way to know what the other events already
    # claimed. Nearest-to-event wins, so a "tonight" post displaces a
    # save-the-date three weeks out rather than the other way round.
    queue["posts"], dropped = apply_cap(queue["posts"], DAILY_SLOT_CAP)
    queue["posts"], dupes = dedupe_pending(queue["posts"])
    qu.save_queue(queue)

    if dupes:
        print(f"    dedupe: dropped {len(dupes)} pending entries that duplicated another (same event/minute/platform)")
    if dropped:
        mine = sum(1 for p in dropped if p.get("monday_event_id") == e["id"])
        others = len(dropped) - mine
        print(f"    cap {DAILY_SLOT_CAP}/day: dropped {len(dropped)} entries "
              f"({mine} from this event, {others} from events further out)")

    return sum(1 for p in queue["posts"]
               if p.get("monday_event_id") == e["id"] and p.get("status") == "pending")


PAGES_BASE = "https://soynopalero.github.io/Azucar-Social-Pipeline"
CADENCE_MEDIA = REPO_ROOT / "docs" / "media" / "cadence"


def host_image_on_pages(local_path, event_id, idx):
    """Copy a flyer into docs/media/cadence/ — the workflow commits it and
    GitHub Pages serves it. Meta fetches post images at posting time, by which
    the Pages deploy (~1 min after commit) is long live."""
    import shutil

    CADENCE_MEDIA.mkdir(parents=True, exist_ok=True)
    ext = Path(local_path).suffix or ".jpg"
    dest = CADENCE_MEDIA / f"{event_id}_{idx}{ext}"
    shutil.copyfile(local_path, dest)
    return f"{PAGES_BASE}/media/cadence/{dest.name}"


CAPTIONS_DIR = REPO_ROOT / "docs" / "captions"


def save_captions_file(item_id, caps):
    """Full paired captions live in the repo (committed by the workflow) —
    Monday's long_text 2000-char cap only holds a preview."""
    CAPTIONS_DIR.mkdir(parents=True, exist_ok=True)
    (CAPTIONS_DIR / f"{item_id}.json").write_text(
        json.dumps({"captions": caps}, ensure_ascii=False, indent=1), encoding="utf-8")


def load_captions_file(item_id):
    p = CAPTIONS_DIR / f"{item_id}.json"
    if not p.exists():
        return None
    try:
        caps = json.loads(p.read_text(encoding="utf-8")).get("captions")
        return caps or None
    except (OSError, json.JSONDecodeError):
        return None


def fit_captions_for_monday(caps, budget=1900):
    """Monday's long_text API writes silently truncate around 2,000 chars —
    storing fewer whole captions beats storing corrupted JSON. (Root cause of
    the Jul 5–8 enqueue failures.)"""
    caps = list(caps)
    while len(caps) > 1 and len(json.dumps(caps, ensure_ascii=False)) > budget:
        caps.pop()
    if caps and len(json.dumps(caps, ensure_ascii=False)) > budget:
        c = caps[0][: budget - 60]
        caps = [c[: max(c.rfind(" "), 1)] + " …"]
    return caps


def parse_captions(raw):
    """Parse the captions column; salvage complete strings from truncated JSON
    (events approved through the bot before the truncation fix)."""
    raw = (raw or "").strip()
    if not raw:
        return []
    try:
        caps = json.loads(raw)
        return [c.strip() for c in caps if isinstance(c, str) and c.strip()]
    except json.JSONDecodeError:
        pass
    dec, caps, i = json.JSONDecoder(), [], raw.find('"')
    while i != -1:
        try:
            s, end = dec.raw_decode(raw, i)
        except json.JSONDecodeError:
            break
        if isinstance(s, str) and s.strip():
            caps.append(s.strip())
        i = raw.find('"', end)
    if caps:
        print(f"  (salvaged {len(caps)} caption(s) from truncated JSON)")
    return caps


def run_enqueue(events, today, now):
    print("=== LIVE enqueue pass ===")
    failures = 0
    for e in events:
        if eligibility(e, today):
            continue  # preview already explains skips
        st = e.get("caption_status") or ""
        try:
            if resolve_tier(e["cadence"]) == "launch" and st in ("", "asked_notes"):
                days_out = (dt.date.fromisoformat(e["date"]) - today).days
                if st == "" and today.weekday() == 0 and days_out <= 6:
                    ask_week_notes(e)
                    monday_set_text(e["id"], COL_CAPTION_STATUS, "asked_notes")
                    print(f"• asked for this week's details: {e['name']} ({e['date']})")
                    continue
                if days_out > LAUNCH_DRAFT_DAYS:
                    print(f"• launch week not open yet (drafts {LAUNCH_DRAFT_DAYS} days out): "
                          f"{e['name']} ({e['date']})")
                    continue
                st = ""
            if st in ("", "regenerate"):
                caps = draft_captions(e)  # paired dicts {flyer, caption}
                save_captions_file(e["id"], caps)  # full set, no truncation
                texts = [c["caption"] for c in caps]
                monday_set_long_text(e["id"], COL_CAPTIONS,
                                     json.dumps(fit_captions_for_monday(texts), ensure_ascii=False))
                monday_set_text(e["id"], COL_CAPTION_STATUS, "needs_review")
                if e.get("caption_feedback"):
                    # One-shot notes: applied to this draft, cleared for the next.
                    monday_set_long_text(e["id"], COL_CAPTION_FEEDBACK, "")
                notify_captions_review(e, caps)
                print(f"• drafted {len(caps)} captions, sent for review: {e['name']}")
            elif st == "needs_review":
                print(f"• awaiting Telegram approval: {e['name']}")
            elif st in ("approved", "approved_own"):
                # Prefer the repo file (full paired set); fall back to the
                # Monday column (bot-approved intake captions, plain strings).
                # approved_own: the venue's own caption from the column instead.
                caps, own = approved_captions(st, load_captions_file(e["id"]), e.get("captions_json"))
                if not caps:
                    raise RuntimeError("own caption chosen but none stored on Monday" if own
                                       else "approved but no captions stored on Monday")
                if own:
                    # Over the drafted set, so a later re-approval (flyer or
                    # date change) still posts their caption, not the drafts.
                    save_captions_file(e["id"], caps)
                n = enqueue_event(e, caps, now)
                monday_set_text(e["id"], COL_CAPTION_STATUS, "queued")
                tg_call("sendMessage", {
                    "chat_id": chat_for(e),
                    "text": f"📅 Queued {n} posts for {e['name']}" + (" with your caption" if own else "")
                            + f" through {e['date']}. They'll go out automatically on schedule.",
                })
                print(f"• queued {n} entries{' (own caption)' if own else ''}: {e['name']}")
            elif st == "queued":
                print(f"• already queued: {e['name']}")
            else:
                print(f"• unknown caption status '{st}': {e['name']} (fix the Caption Status column)")
        except Exception as ex:
            failures += 1
            print(f"• ERROR {e['name']}: {type(ex).__name__}: {ex}")
    return failures


# ---------- Stories pass ----------
STORY_MEDIA = REPO_ROOT / "docs" / "media" / "stories"
STORY_URL_BASE = f"{PAGES_BASE}/media/stories/"
# A frame built in this run is on GitHub Pages about a minute after the run
# commits. A story going out sooner than this keeps the frame it already has
# (which is live) instead of failing on a picture Meta cannot fetch yet.
STORY_REFRAME_LEAD_MIN = 10


def story_eligible(e, today):
    """Stories need only a live date and a flyer — no price, description or
    caption approval, since nothing but the artwork goes out."""
    if not e["date"] or e["phase"] in HIDDEN_PHASES or not e["has_flyer"]:
        return False
    try:
        ed = dt.date.fromisoformat(e["date"])
    except ValueError:
        return False
    return ed >= today and resolve_tier(e["cadence"]) in STORY_RUNGS


def story_slots(e, today, now):
    ed = dt.date.fromisoformat(e["date"])
    out = []
    for offset, slot in STORY_RUNGS[resolve_tier(e["cadence"])]:
        d = ed - dt.timedelta(days=offset)
        if d < today or (d - today).days > STORY_LOOKAHEAD_DAYS:
            continue
        if to_local_dt(d, slot) < now:
            continue
        out.append((d, slot))
    return out


def make_story_image(src, out):
    """1080x1920 story frame: the whole flyer centred, a blurred, darkened copy
    of itself filling the rest — so nothing on the artwork is ever cropped."""
    from PIL import Image, ImageEnhance, ImageFilter

    img = Image.open(src).convert("RGB")
    scale = max(STORY_W / img.width, STORY_H / img.height)
    bw, bh = round(img.width * scale), round(img.height * scale)
    left, top = (bw - STORY_W) // 2, (bh - STORY_H) // 2
    bg = img.resize((bw, bh)).crop((left, top, left + STORY_W, top + STORY_H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.5)
    fit = min(STORY_W / img.width, STORY_H / img.height)
    fw, fh = round(img.width * fit), round(img.height * fit)
    bg.paste(img.resize((fw, fh)), ((STORY_W - fw) // 2, (STORY_H - fh) // 2))
    out.parent.mkdir(parents=True, exist_ok=True)
    bg.save(out, "JPEG", quality=88)


def story_frame_name(e):
    """A story frame is named after the flyer it was cut from: the first file
    on the board. A replaced flyer is therefore a new name, which the next run
    builds, and the stories still waiting move over to it. (Until 2026-12-29
    the name was the event id alone and the frame was made once, so stories
    kept showing artwork that had been taken off the board.)"""
    assets = e.get("flyer_assets") or []
    first = "".join(ch for ch in str(assets[0]) if ch.isalnum()) if assets else ""
    return f"{e['id']}_{first}.jpg" if first else f"{e['id']}.jpg"


def story_image_url(e):
    out = STORY_MEDIA / story_frame_name(e)
    if not out.exists():
        make_story_image(download_flyer_files(e, cap=1)[0], out)
    return STORY_URL_BASE + out.name


def _is_event_frame(url, event_id):
    """True for a frame this engine made for the event: <id>.jpg (the old
    name) or <id>_<flyer asset>.jpg. Anything else is a picture a person
    chose and is not ours to swap."""
    if not url.startswith(STORY_URL_BASE):
        return False
    name = url[len(STORY_URL_BASE):].split("?")[0]
    if not name.endswith(".jpg"):
        return False
    stem, eid = name[:-4], str(event_id)
    return stem == eid or (stem.startswith(eid + "_") and stem[len(eid) + 1:].isdigit())


def stale_story_entries(posts, e, now, plan=None):
    """Pending stories of this event still pointing at a frame cut from a
    flyer that is no longer the first one on the board. Left alone: hand-pinned
    entries, stories carrying a picture of their own, and a story about to go
    out (the new frame is not on Pages yet; see STORY_REFRAME_LEAD_MIN)."""
    import spread

    want = STORY_URL_BASE + story_frame_name(e)
    soon = now + dt.timedelta(minutes=STORY_REFRAME_LEAD_MIN)
    out = []
    for p in posts:
        if p.get("status") != "pending" or p.get("format") != "story" or p.get("pinned"):
            continue
        if p.get("monday_event_id") != e["id"]:
            continue
        url = p.get("image_url") or ""
        if url == want or not _is_event_frame(url, e["id"]):
            continue
        if spread.release_time(p, plan) <= soon:
            continue
        out.append(p)
    return out


def event_is_dead(e):
    """Cancelled / Completed on the board, or Social Cadence switched Off:
    nothing more should go out for it (the bot's /delete sets both)."""
    return e.get("phase") in HIDDEN_PHASES or " ".join(str(e.get("cadence") or "").lower().split()) == "off"


def withdraw_dead(posts, events, today):
    """Drop pending entries that should no longer post: every pending story of
    an event that is not story-eligible any more, and every pending FEED post
    of a board event that is dead. Feed posts of events still on the board
    but merely ineligible (say, the flyer was pulled) are left alone, as are
    hand-scheduled entries with no board event. Returns (kept, withdrawn)."""
    live = {e["id"] for e in events if story_eligible(e, today)}
    dead = {e["id"] for e in events if event_is_dead(e)}
    kept, gone = [], []
    for p in posts:
        pending = p.get("status") == "pending"
        ev = p.get("monday_event_id")
        if pending and p.get("format") == "story" and ev not in live:
            gone.append(p)
        elif pending and p.get("format") != "story" and ev in dead:
            gone.append(p)
        else:
            kept.append(p)
    return kept, gone


def run_stories(events, today, now):
    """Queue the coming week's stories. Idempotent: a story already queued for
    an event at a given time is left alone, and pending stories for events that
    were cancelled or switched Off are withdrawn (and so are their feed posts)."""
    import queue_utils as qu

    print("=== Stories pass ===")
    queue = qu.load_queue()
    live = {e["id"] for e in events if story_eligible(e, today)}
    queue["posts"], gone = withdraw_dead(queue["posts"], events, today)
    withdrawn = len(gone)
    for p in gone:
        print(f"  withdrawn: {p.get('platform')} {p.get('format') or 'feed'} {p.get('scheduled_for_utc', '')[:16]} ({p.get('campaign')})")
    # Not a story job, but this is the one pass that walks the whole queue on
    # every run: make sure each pending feed post states its event's age.
    aged = stamp_age_lines(queue["posts"], events)
    if aged:
        print(f"• age line added to {aged} pending feed caption(s)")
    have = {(p.get("monday_event_id"), p.get("scheduled_for_utc"), p.get("platform"))
            for p in queue["posts"] if p.get("format") == "story"}

    import spread
    plan = spread.story_day_plan(queue["posts"])

    added, failures, reframed = 0, 0, 0
    created = now.isoformat()
    for e in events:
        if e["id"] not in live:
            continue
        todo = []
        for d, s in story_slots(e, today, now):
            utc = to_local_dt(d, s).astimezone(dt.timezone.utc)
            for platform in PLATFORMS:
                if (e["id"], utc.isoformat(), platform) not in have:
                    todo.append((utc, s, platform))
        # The flyer was replaced since these were queued: they follow it.
        stale = stale_story_entries(queue["posts"], e, now, plan)
        if not todo and not stale:
            continue
        try:
            url = story_image_url(e)
        except Exception as ex:
            failures += 1
            print(f"• ERROR story image {e['name']}: {type(ex).__name__}: {ex}")
            continue
        for p in stale:
            p["image_url"] = url
        if stale:
            reframed += len(stale)
            print(f"• new flyer: {len(stale)} waiting story entries now show it: {e['name']} ({e['date']})")
        campaign = "story_" + "".join(ch if ch.isalnum() else "_" for ch in (e["name"] or "").lower()).strip("_")
        for utc, s, platform in todo:
            queue["posts"].append({
                "id": qu.new_post_id(utc),
                "platform": platform,
                "format": "story",
                "scheduled_for_utc": utc.isoformat(),
                "image_url": url,
                "caption": "",
                "status": "pending",
                "created_at": created,
                "posted_at": None,
                "result": None,
                "campaign": campaign,
                "monday_event_id": e["id"],
                "event_date": e["date"],
                "slot": s,
                "tier": resolve_tier(e["cadence"]),
            })
            added += 1
        if todo:
            print(f"• {len(todo)} story entries: {e['name']} ({e['date']})")
    # Same story queued twice (two runs from one commit, or a duplicate Monday
    # item) collapses to one; then the story tray gets its own daily cap,
    # nearest event first, so a busy week cannot put ten stories up in one
    # morning. A capped-out story is simply re-offered (and re-capped) on the
    # next run, so dropping it here loses nothing.
    queue["posts"], dupes = dedupe_pending(queue["posts"])
    queue["posts"], capped = apply_story_cap(queue["posts"], STORY_CAP)
    if dupes:
        print(f"• dedupe: dropped {len(dupes)} duplicate pending entries")
    if capped:
        days = sorted({p.get("scheduled_for_utc", "")[:10] for p in capped})
        print(f"• story cap {STORY_CAP}/day/platform: dropped {len(capped)} entries on {', '.join(days)}")
    if added or withdrawn or dupes or capped or aged or reframed:
        qu.save_queue(queue)
    print(f"stories: {added} added, {reframed} moved to a new flyer, {withdrawn} withdrawn, {len(dupes)} duplicates removed, {len(capped)} over cap")
    return failures


# ---------- Preview ----------
def build_preview(events, today, now):
    eligible, skipped = [], []
    for e in events:
        r = eligibility(e, today)
        (skipped if r else eligible).append((e, r))

    stamp = now.astimezone(LOCAL_TZ).strftime("%Y-%m-%d %H:%M %Z")
    lines = [
        "# Social cadence - dry-run preview",
        "",
        f"Generated {stamp} - **nothing posted, queue untouched**",
        "",
        f"Eligible events: **{len(eligible)}** - Skipped: **{len(skipped)}**",
        "",
    ]

    total = 0
    for e, _ in sorted(eligible, key=lambda x: x[0]["date"]):
        ed = dt.date.fromisoformat(e["date"])
        sched = schedule_for(ed, e["cadence"], today)
        future = [(d, s) for (d, s) in sched if to_local_dt(d, s) >= now]
        entries = len(future) * len(PLATFORMS)
        total += entries
        lines += [
            f"## {e['name']} - {e['date']}  ({e['cadence'].capitalize()})",
            f"{len(future)} posts x {len(PLATFORMS)} platforms = **{entries}** queue entries",
            "",
            "| When (Pacific) | Slot |",
            "|---|---|",
        ]
        lines += [f"| {fmt_dt(to_local_dt(d, s))} | {s} |" for d, s in future]
        lines.append("")

    if skipped:
        lines += ["---", "", "### Skipped (not eligible yet)", ""]
        for e, r in sorted(skipped, key=lambda x: (x[0]["name"] or "")):
            lines.append(f"- **{e['name'] or '(unnamed)'}** - {', '.join(r)}")
        lines.append("")

    lines += [f"**Total queue entries that would be created: {total}**", ""]
    return "\n".join(lines)


# ---------- Offline self-test ----------
def parser_selftest():
    """Guard the caption parser against the shapes the model actually emits."""
    cases = [
        ("clean array",
         '[{"flyer": 1, "caption": "One"}, {"flyer": 2, "caption": "Two"}]', 2),
        # The 2026-08-31 failure: real line breaks inside the caption string.
        ("raw newlines in caption",
         '[\n  {"flyer": 1, "caption": "Hype line.\n\n📍 327 W Lewis St\n🎟️ $10"},\n'
         '  {"flyer": 2, "caption": "Spotlight.\n\nDoors 8pm"}\n]', 2),
        ("code fence around it",
         '```json\n[{"flyer": 1, "caption": "One"}]\n```', 1),
        # Truncated at max_tokens: keep the complete objects, drop the partial one.
        ("truncated mid-array",
         '[{"flyer": 1, "caption": "One"}, {"flyer": 2, "caption": "Two"}, {"flyer": 3, "capt', 2),
        ("prose, no array", "Sure! Here are some captions for the show.", 0),
    ]
    failures = 0
    for name, text, want in cases:
        got = len(parse_caption_array(text, ["img1", "img2"], "2026-09-05"))
        ok = got == want
        failures += 0 if ok else 1
        print(f"  [{'ok ' if ok else 'FAIL'}] {name}: {got} caption(s), expected {want}")
    return failures


def selftest():
    print("Caption-parser self-test\n")
    failures = parser_selftest()
    print()

    # --- withdrawing dead events' posts ---
    ok_ev = {"id": "A", "name": "A", "date": "2026-12-05", "phase": "Planning", "cadence": "Marquee", "has_flyer": True}
    dead_ev = dict(ok_ev, id="B", phase="Cancelled")
    off_ev = dict(ok_ev, id="C", cadence="Off")
    noflyer_ev = dict(ok_ev, id="D", has_flyer=False)
    q = [
        {"id": 1, "status": "pending", "monday_event_id": "A"},
        {"id": 2, "status": "pending", "monday_event_id": "B"},
        {"id": 3, "status": "pending", "monday_event_id": "C", "format": "story"},
        {"id": 4, "status": "pending", "monday_event_id": "C"},
        {"id": 5, "status": "posted", "monday_event_id": "B"},
        {"id": 6, "status": "pending", "monday_event_id": "D"},
        {"id": 7, "status": "pending", "monday_event_id": "D", "format": "story"},
        {"id": 8, "status": "pending"},
    ]
    kept, gone = withdraw_dead(q, [ok_ev, dead_ev, off_ev, noflyer_ev], dt.date(2026, 11, 5))
    assert sorted(p["id"] for p in gone) == [2, 3, 4, 7], [p["id"] for p in gone]
    assert sorted(p["id"] for p in kept) == [1, 5, 6, 8], "posted entries, live events, hand-scheduled posts untouched; no-flyer keeps its feed post"
    print("Withdraw-dead rules OK\n")

    # --- a replaced flyer gets a new story frame, and waiting stories follow it ---
    fev = {"id": "77", "name": "F", "flyer_assets": ["111", "222"]}
    base = STORY_URL_BASE
    assert story_frame_name(fev) == "77_111.jpg"
    assert story_frame_name(dict(fev, flyer_assets=["222", "111"])) == "77_222.jpg", "the first flyer on the board is the one stories show"
    assert story_frame_name({"id": "77"}) == "77.jpg" and story_frame_name(dict(fev, flyer_assets=[])) == "77.jpg"
    assert _is_event_frame(base + "77.jpg", "77") and _is_event_frame(base + "77_999.jpg", "77")
    assert not _is_event_frame(base + "77_999.jpg", "7"), "another event's id is not a prefix match"
    assert not _is_event_frame(base + "77_en.jpg", "77"), "a hand-made frame is not ours"
    assert not _is_event_frame("https://example.com/77.jpg", "77")

    def st(i, url, **kw):
        return dict({"id": i, "status": "pending", "format": "story", "platform": "instagram",
                     "monday_event_id": "77", "scheduled_for_utc": "2026-12-31T19:00:00+00:00",
                     "image_url": url}, **kw)

    t0 = dt.datetime(2026, 12, 29, 20, 0, tzinfo=dt.timezone.utc)
    sq = [
        st("a", base + "77.jpg"),                                    # the old name
        st("b", base + "77_999.jpg", slot="morning"),                # the flyer before this one
        st("c", base + "77_111.jpg"),                                # already on the current flyer
        st("d", base + "77_999.jpg", pinned=True),                   # hand-pinned
        st("e", base + "77_en.jpg"),                                 # a hand-made frame
        st("f", "https://example.com/own.jpg"),                      # someone's own picture
        st("g", base + "77_999.jpg", status="posted"),               # history
        st("h", base + "77_999.jpg", monday_event_id="78"),          # another event
        st("i", base + "77_999.jpg", scheduled_for_utc="2026-12-29T20:05:00+00:00"),  # goes out in 5 minutes
        dict(st("j", base + "77_999.jpg"), format=None),             # a feed post
    ]
    got = [p["id"] for p in stale_story_entries(sq, fev, t0)]
    assert got == ["a", "b"], got

    import tempfile
    g = globals()
    saved = (g["STORY_MEDIA"], g["make_story_image"], g["download_flyer_files"])
    built = []
    with tempfile.TemporaryDirectory() as tmp:
        g["STORY_MEDIA"] = Path(tmp)
        g["download_flyer_files"] = lambda e, cap=12: ["flyer-%s" % e["flyer_assets"][0]]
        g["make_story_image"] = lambda src, out: (built.append(src), out.write_bytes(b"x"))
        try:
            u1, u1b = story_image_url(fev), story_image_url(fev)
            u2 = story_image_url(dict(fev, flyer_assets=["222"]))
        finally:
            g["STORY_MEDIA"], g["make_story_image"], g["download_flyer_files"] = saved
    assert u1 == u1b == base + "77_111.jpg" and u2 == base + "77_222.jpg", (u1, u1b, u2)
    assert built == ["flyer-111", "flyer-222"], "made once per flyer, and again when the flyer changes: %r" % built
    print("Story frame follows the flyer OK\n")

    # --- caption roles -> posting slots ---
    caps = [{"role": "general", "caption": "g1"}, {"role": "general", "caption": "g2"},
            {"role": "week", "caption": "w1"}, {"role": "week", "caption": "w2"},
            {"role": "day", "caption": "d1"}]
    got = [c["caption"] for c in assign_captions(caps, [24, 17, 12, 8, 5, 3, 0])]
    assert got == ["g1", "g2", "g1", "g2", "w1", "w2", "d1"], got
    got = [c["caption"] for c in assign_captions(caps, [24, 10, 3, 0])]
    assert got == ["g1", "g2", "w1", "d1"], got
    got = [c["caption"] for c in assign_captions(caps[:3], [6, 4, 2, 0])]
    assert got == ["w1", "g1", "g2", "g1"], "week caption used once, general fills the rest; no day caption -> general"
    assert assign_captions(["a", "b", "c"], [10, 3, 0]) == ["a", "b", "c"], "legacy string sets rotate as before"
    assert assign_captions([{"caption": "only"}], [5, 0]) == [{"caption": "only"}] * 2
    parsed = parse_caption_array('[{"flyer":1,"role":"DAY","caption":"x"},{"caption":"y","role":"bogus"},"z"]', [], "2026-11-21")
    assert [c["role"] for c in parsed] == ["day", "general", "general"], parsed
    lw = [{"caption": "lineup"}, {"caption": "deal"}, {"caption": "tonight"}]
    got = [c["caption"] for c in launch_assign(lw, [3, 1, 0])]
    assert got == ["lineup", "deal", "tonight"], got
    got = [c["caption"] for c in launch_assign(lw, [1, 0])]
    assert got == ["deal", "tonight"], "a late-created launch night still ends on the tonight caption: %s" % got
    assert launch_assign(["a", "b"], [1, 0]) is None, "only a full 3-caption launch set is matched by day"
    assert launch_assign([{"caption": "x", "role": "day"}] * 3, [1, 0]) is None, "role-tagged sets go through assign_captions"
    print("Caption-role assignment OK\n")

    # --- the venue's own caption instead of the drafted set ---
    drafted = [{"flyer": 1, "caption": "draft one"}, {"flyer": 2, "caption": "draft two"}]
    mine = "Our own words 💃\nline two with \"quotes\"\n#AzucarPasco"
    col = json.dumps([mine], ensure_ascii=False)
    assert approved_captions("approved", drafted, col) == (drafted, False), "Approve posts the drafted set"
    assert approved_captions("approved", None, col) == ([mine], False), "bot intake: no file, the column as plain strings"
    got, own = approved_captions("approved_own", drafted, col)
    assert own and got == [{"caption": mine}], "their caption, word for word, never the drafts: %r" % (got,)
    assert approved_captions("approved_own", drafted, "") == ([], True), "nothing stored -> the caller raises, the drafts are not used"
    got = [_caption_text(c) for c in assign_captions(got, [24, 10, 3, 0])]
    assert got == [mine] * 4, "one caption on every slot"
    assert launch_assign([{"caption": mine}], [3, 1, 0]) is None, "a launch night falls back to the same rotation"
    assert _paired_image({"caption": mine}, ["u1", "u2"], 3) == "u2", "no flyer pairing -> the flyers still rotate"
    assert ensure_age_line(mine, "21+") == "Our own words 💃\nline two with \"quotes\"\n🔞 21+\n#AzucarPasco", "the age rule still applies to it"
    datas = [b["callback_data"] for row in review_keyboard("13876261944")["inline_keyboard"] for b in row]
    assert datas == ["cap:approve:13876261944", "cap:regen:13876261944", "cap:own:13876261944"], datas
    assert all(len(d.encode()) <= 64 for d in datas), "Telegram's callback_data limit"
    print("Own-caption approval OK\n")

    # --- every event post states the age ---
    info = "Hook line. 🎨\n\n📅 Thursday, January 7th — 6PM–8PM\n📍 Azucar at Out & About — 327 W Lewis St, Pasco WA\n💵 $25"
    tags = "#AzucarPasco #OutAndAbout #PascoWA"
    got = ensure_age_line(info + "\n" + tags, "21+")
    assert got == info + "\n🔞 21+\n" + tags, "age goes between the price line and the hashtags: %r" % got
    assert ensure_age_line(got, "21+") == got, "stamping twice changes nothing"
    got = ensure_age_line(info + "\n\n" + tags, "18+")
    assert got == info + "\n🔞 18+\n\n" + tags, "a blank line before the hashtags stays below the age: %r" % got
    assert ensure_age_line(info, "All Ages") == info + "\n👪 All Ages", "no hashtags -> the age closes the caption"
    for said in ("Doors 8:30, show 9PM, 21+ — bring ID.", "💵 $20 cover • 21+", "🔞 21 +"):
        assert ensure_age_line(said + "\n" + tags, "21+") == said + "\n" + tags, "already says it: %r" % said
    assert ensure_age_line("$121+ in prizes\n" + tags, "21+") == "$121+ in prizes\n🔞 21+\n" + tags, "121+ is not an age"
    got = ensure_age_line(info + "\n🔞 18+\n" + tags, "21+")
    assert got == info + "\n🔞 21+\n" + tags, "a stale age line is replaced, not doubled: %r" % got
    got = ensure_age_line(info + "\n🔞 21+\n" + tags, "18+ until 11pm")
    assert got == info + "\n🔞 18+ until 11PM\n" + tags, got
    assert ensure_age_line(got, "18+ until 11pm") == got
    got = ensure_age_line(info + "\n🍹 21+ to drink\n" + tags, "All Ages")
    assert got == info + "\n🍹 21+ to drink\n👪 All Ages\n" + tags, "a line that says more than an age is kept: %r" % got
    slay = "Tickets $10 online or $15 at the door. This is 21+ only. Mark it.\n\n💵 $10 online / $15 at door\n🔞 21+\n" + tags
    got = ensure_age_line(slay, "18+")
    assert "21+" not in got and "This is 18+ only." in got and "\n🔞 18+\n" in got, "the wrong age goes from the sentences too: %r" % got
    assert ensure_age_line(got, "18+") == got
    both = info + "\n🔞 18+ to party • 21+ to drink\n" + tags
    assert ensure_age_line(both, "18+") == both, "the bar's age is not the door's"
    bar = "Drinks are 21+, the show is 18+.\n" + tags
    assert ensure_age_line(bar, "18+") == bar
    got = ensure_age_line("Bring the crew, 18+ welcome!\n" + tags, "21+")
    assert got == "Bring the crew, 21+ welcome!\n" + tags, got
    assert age_conflicts("Family night! 21+ only after dark.\n👪 All Ages", "All Ages") == ["21+"]
    assert age_conflicts(info + "\n🍹 21+ to drink\n👪 All Ages", "All Ages") == []
    assert age_conflicts("18+ until 11PM, then 21+\n🔞 21+", "21+") == ["18+"]
    assert age_conflicts(slay, "21+") == [] and age_conflicts(slay, "18+") == ["21+"]
    assert ensure_age_line(info, None) == info and ensure_age_line(info, "") == info, "no age on the board -> untouched"
    assert ensure_age_line("", "21+") == "", "stories have no caption and get none"
    assert age_line("  21+ ") == "🔞 21+" and age_line("16+") == "Ages: 16+" and age_line(None) is None
    assert parse_item({"id": "1", "name": "X", "column_values": [
        {"id": COL_AGE, "type": "status", "text": "21+", "label": "21+"}]})["age"] == "21+"
    assert parse_item({"id": "1", "name": "X", "column_values": []})["age"] is None
    ready = {"id": "1", "name": "X", "date": "2099-01-01", "phase": "Planning", "cadence": "marquee",
             "has_flyer": True, "price": "$5", "description": "d", "age": "21+"}
    assert eligibility(ready, dt.date(2026, 12, 29)) == []
    assert eligibility(dict(ready, age=None), dt.date(2026, 12, 29)) == ["no age set"]
    q = [
        {"id": 1, "status": "pending", "monday_event_id": "A", "caption": info + "\n" + tags},
        {"id": 2, "status": "posted", "monday_event_id": "A", "caption": info + "\n" + tags},
        {"id": 3, "status": "pending", "monday_event_id": "A", "format": "story", "caption": ""},
        {"id": 4, "status": "pending", "caption": info},
        {"id": 5, "status": "pending", "monday_event_id": "B", "caption": info},
        {"id": 6, "status": "pending", "monday_event_id": "A", "caption": info + "\n🔞 21+\n" + tags},
    ]
    n = stamp_age_lines(q, [{"id": "A", "age": "21+"}, {"id": "B", "age": None}])
    assert n == 1 and q[0]["caption"] == info + "\n🔞 21+\n" + tags, (n, q[0]["caption"])
    assert q[1]["caption"] == info + "\n" + tags, "posted entries are history"
    assert q[2]["caption"] == "" and q[3]["caption"] == info and q[4]["caption"] == info
    assert stamp_age_lines(q, [{"id": "A", "age": "21+"}]) == 0, "second pass is a no-op"
    print("Age-line rules OK\n")

    today = dt.date(2026, 7, 1)
    event = dt.date(2026, 8, 8)  # ~5.4 weeks out (a Saturday)
    print(f"Self-test - event {event}, today {today} ({(event - today).days} days out)\n")
    for cad in ("marquee", "one-time", "every week"):
        sched = schedule_for(event, cad, today)
        print(f"=== {cad.upper()}: {len(sched)} posts ({len(sched) * len(PLATFORMS)} queue entries) ===")
        for d, s in sched:
            print(f"  {d.strftime('%a %Y-%m-%d')}  {s}  (T-{(event - d).days})")
        print()

    # --- tier rules ---
    assert resolve_tier("Marquee") == "marquee"
    assert resolve_tier("  ONE-TIME ") == "one-time"
    assert resolve_tier("Standard") == "marquee", "legacy labels must keep working"
    assert resolve_tier("Aggressive") == "marquee"
    assert resolve_tier("Big Show") == "marquee", "the one-day-old name must still resolve"
    assert resolve_tier("Light") == "one-time"
    assert resolve_tier("Off") is None
    assert resolve_tier("") is None and resolve_tier(None) is None

    # A ladder is a fixed budget, whatever else is on the board. This is the
    # property the old rate model could not hold.
    assert len(schedule_for(event, "marquee", today)) == 7
    assert len(schedule_for(event, "one-time", today)) == 4
    assert schedule_for(event, "every week", today) == []

    # Day-of is always the evening slot.
    day_of = [(d, s) for d, s in schedule_for(event, "marquee", today) if d == event]
    assert day_of and day_of[0][1] == "evening", day_of

    # Pedro's marquee month, per week counted back from the event
    # (week 4 out, 3 out, 2 out, week of): posts 1/1/2/3, stories 2/2/2/4
    # (was 5 until the afternoon day-of story went, 2026-10-27).
    def per_week(offsets):
        return [sum(1 for o in offsets if lo <= o <= lo + 6) for lo in (21, 14, 7, 0)]
    assert per_week(TIERS["marquee"]["days_before"]) == [1, 1, 2, 3]
    assert per_week([o for o, _ in STORY_RUNGS["marquee"]]) == [2, 2, 2, 4]
    # Day-of is exactly one story for a marquee night.
    assert [s for o, s in STORY_RUNGS["marquee"] if o == 0] == ["morning"]
    assert per_week(TIERS["one-time"]["days_before"]) == [1, 0, 1, 2]
    assert per_week([o for o, _ in STORY_RUNGS["one-time"]]) == [1, 2, 3, 4]
    assert STORY_RUNGS["every week"] == [(0, "morning")]

    # An event added late starts partway down its ladder rather than trying to
    # post into the past — and still keeps its day-of post.
    late = schedule_for(event, "marquee", event - dt.timedelta(days=3))
    assert len(late) == 2, late          # the 3 and 0 rungs
    assert all(d >= event - dt.timedelta(days=3) for d, _ in late)
    assert late[-1][0] == event

    # An event today still gets its one post rather than nothing.
    assert len(schedule_for(event, "one-time", event)) == 1

    # Launch: three feed posts a week on fixed slots, "tonight" in the morning.
    fri = dt.date(2026, 10, 2)
    launch = schedule_for(fri, "launch", fri - dt.timedelta(days=7))
    assert [(fri - d).days for d, _ in launch] == [3, 1, 0], launch
    assert [s for _, s in launch] == ["evening", "evening", "morning"], launch
    assert resolve_tier("Launch") == "launch"

    # The launch window closes by itself after LAUNCH_WEEKS weeks.
    evs = [{"name": "Candy Shop", "date": (fri + dt.timedelta(weeks=w)).isoformat(),
            "cadence": "launch"} for w in range(8)]
    evs.append({"name": "Karaoke", "date": fri.isoformat(), "cadence": "every week"})
    apply_launch_window(evs)
    assert [e["cadence"] for e in evs[:8]] == ["launch"] * 6 + ["every week"] * 2, evs
    assert evs[8]["cadence"] == "every week"

    # Stories: every tier that posts gets a day-of story; Off gets none.
    for tier in ("marquee", "one-time", "every week", "launch"):
        assert any(o == 0 for o, _ in STORY_RUNGS[tier]), tier
    ev = {"id": "1", "name": "X", "date": fri.isoformat(), "phase": None,
          "has_flyer": True, "cadence": "every week"}
    wed = fri - dt.timedelta(days=2)
    wed_now = dt.datetime(wed.year, wed.month, wed.day, 8, tzinfo=LOCAL_TZ)
    assert story_eligible(ev, wed)
    # A recurring night gets the day-of story only (once a week).
    assert story_slots(ev, wed, wed_now) == [(fri, "morning")]
    ev["cadence"] = "launch"
    assert len(story_slots(ev, wed, wed_now)) == 4
    ev["cadence"] = "off"
    assert not story_eligible(ev, wed)

    print("tier rules: all checks passed\n")

    if failures:
        sys.exit(f"{failures} caption-parser self-test case(s) failed.")


def main():
    ap = argparse.ArgumentParser(description="Compute the social cadence schedule (dry-run by default).")
    ap.add_argument("--write", action="store_true", help="save preview to docs/cadence_preview.md")
    ap.add_argument("--enqueue", action="store_true",
                    help="LIVE: draft captions -> Telegram approval -> write approved schedules into posts_queue.json")
    ap.add_argument("--selftest", action="store_true", help="offline schedule-math test (no Monday call)")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(LOCAL_TZ).date()
    events = fetch_events()
    apply_launch_window(events)

    failures = 0
    if args.enqueue:
        failures = run_enqueue(events, today, now)
        failures += run_stories(events, today, now)
        print()

    md = build_preview(events, today, now)
    print(md)
    if args.write:
        PREVIEW_PATH.parent.mkdir(exist_ok=True)
        PREVIEW_PATH.write_text(md, encoding="utf-8")
        print(f"\nWrote {PREVIEW_PATH}")

    if failures:
        # Fail the workflow loudly — a silent green run hides broken captioning.
        sys.exit(f"{failures} event(s) failed during the enqueue pass — see ERROR lines above.")


if __name__ == "__main__":
    try:
        main()
    except MondayError as e:
        sys.exit(f"Monday API error: {e}")
