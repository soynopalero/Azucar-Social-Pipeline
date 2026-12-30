# How posting works now

Three moving parts. In order of how much they matter:

## 1. The daily cap — `code/cap_queue.py`

**No more than 2 feed posts and 5 stories a day** (since 2026-10-26; it was 4
and 4), across every event on the board. One slot is one Instagram post plus
its Facebook mirror.

This is the backstop, and it is the one rule that cannot be argued with by a
single event. It exists because the scheduler is per-event and per-event rules
multiply: twelve events each behaving reasonably produced 20–36 posts a day.

What it cost us, from `data/insights/ig_media.json` (105 days of real reach):

| Posts that day | Reach per post | Total reach that day |
|---|---:|---:|
| 1–2 | 335 | 572 |
| **3–5** | **288** | **1,268** |
| 6–9 | 179 | 1,996 |
| 10–14 | 148 | 2,071 |
| 15+ | 106 | 2,511 |

1–2 a day is too few — it more than halves the people reached. Past 5 the
total stops moving while every post keeps losing reach. 3–5 is the band.

When a day is over cap, **tier wins first**: Marquee, then Launch (a new
night), then One-time, then Every week. Within a tier, nearest-to-event wins,
and evening beats morning. This is a strict tier sort (Pedro's call,
2026-10-26), so a marquee save-the-date can bump a one-off's day-of post; the
trade-off is deliberate.

**Recurring nights are reminded once a week.** An Every-week event keeps one
slot per Mon-Sun week in each tray — the one nearest the night — whatever
else was queued for it. Both rules run inside the same `cap_queue.py` pass.

**Overruling the cap for one show.** A hand-added queue entry with
`"pinned": true` is left alone by both caps: it is neither dropped nor counted
toward the day, and a caption re-approval does not wipe it. Use it when a show
must get more than the ladder gives it (first used for the Vida Amore Red
Party, 2026-12-08). Nothing sets it automatically.

Run it by hand any time: `python code/cap_queue.py --dry-run`

## 2. Tiers — the board's Cadence column

Each event's Cadence column picks a **total budget**, written as the days
before the event that each post lands on:

| Tier | Ladder | Posts |
|---|---|---:|
| Marquee | 24, 17, 12, 8, 5, 3, 0 (a month: 1 · 1 · 2 · 3 per week) | 7 |
| One-time | 24, 10, 3, 0 (a month: 1 · 0 · 1 · 2 per week) | 4 |
| Every week | — | 0 |
| Launch | 3, 1, 0 — every week, for 6 weeks | 3 / week |

Back-loaded on purpose: nobody commits to a Tuesday bar night three weeks out.
The first rung plants the date, the last one converts it. Day-of always posts
in the evening, where the followers-online curve peaks.

**Every-week nights get zero posts of their own** — karaoke, heels class,
industry night. They ride the Monday round-up and stories. That is where the
budget for the marquee shows comes from: karaoke alone had been taking 18 posts
for one night, the heels class 32.

**Launch is for a new weekly night** (Candy Shop was the first). Every week
assumes people already know the night exists; a new one has no habit yet. For
its first 6 weeks, counted from the first date labelled Launch, each night gets
three feed posts — the lineup at 7 PM three days out, the special / deal at
7 PM the day before, "tonight" at 11 AM — then the engine treats it as Every
week on its own. Set Launch on the dates once; nothing has to be switched back.

Launch captions are drafted fresh each week, 3 days out. On the Monday before,
the bot asks in Telegram what's special that week (guest DJ, flavor of the
week); a reply lands in Campaign Notes and feeds the draft. No reply means
general copy for the night.

The old labels still work — Standard and Aggressive map to Marquee, Light to
One-time — so the board can be relabelled whenever, not in lockstep with a
deploy.

### Which caption goes on which day

**Switched off for now** (`ROLE_CAPTIONS = False` in `code/cadence_engine.py`; the
Vida Amore Nov 21 set was drafted with it on and keeps its roles). When on, the
engine drafts captions with a **role**: three `general`
ones that rotate through the lead-up weeks, two `week` ones for the final six
days (this Saturday, countdown, reserve a table) and one `day` one for the day
of (tonight, doors and show time first). `assign_captions()` in
`code/cadence_engine.py` maps them onto the ladder; a set with no roles (older
events, bot intake) rotates exactly as before. Telegram labels the week and
day variants when it sends them for approval. Captions also never name the
room — "Azúcar", or "la pista" for the floor.

### Using your own caption

The venue can post its own caption instead of a drafted set, two ways:

- **At intake** (Marquee and One-time events): the bot's last step asks
  "I have my own / Write them for me". An own caption goes to the board already
  `approved`, so nothing is drafted and nothing waits for a second approval.
- **On the "Captions ready" message** (any event that got a drafted set): the
  **✍️ Use my own caption** button. The bot takes the pasted caption, makes any
  small edits asked for, writes it to the Captions column and sets Caption
  Status to `approved_own`. The engine then queues the schedule with it and
  saves it over the drafted set in `docs/captions/<item id>.json`.

Either way the one caption goes on every post of the event's schedule, word for
word, with the flyers still rotating. The age rule below still applies to it.
The bot knows the button as `cap:own:<item id>` — deploy the bot before any
engine change that adds a button.

### Every post states the age

The board's **Age** column is the only source for it (since 2026-12-29). The
engine hands the age to the caption writer, then checks the result itself: a
caption with no age gets the line added above the hashtags (`🔞 21+`, `🔞 18+`,
`🔞 18+ until 11PM`, `👪 All Ages`), and a caption that gives a different age
to get in — on its own line or in a sentence ("this is 21+ only") — is
corrected to the board's. An age about drinking ("21+ to drink") is left as
written. Every run also sweeps the pending feed posts already
in the queue, so changing Age on the board fixes what is scheduled. Posts that
already went out are not touched. An event with no Age set is not drafted — it
shows under "Skipped" in the preview as `no age set`.

Before this the engine never read the column, so captions only carried an age
when the model guessed one, and it sometimes guessed wrong (an 18+ show went
out as 21+). Stories have no caption: there the age has to be on the flyer.

### Stories

Every event that isn't Off gets stories, queued by the same daily engine run
for the coming 30 days. The flyer is the story (blurred-fill 1080×1920, made
once per flyer into `docs/media/stories/`), so there is no caption and nothing
to approve. They post to Instagram and Facebook, and sit **outside the daily
cap** — a different tray, so they don't bury feed posts.

**A replaced flyer replaces the story** (since 2026-12-29). The frame is named
`<event id>_<flyer asset id>.jpg` after the first flyer on the board, so when
that flyer changes the next engine run makes a new frame and moves the stories
still waiting onto it. Not moved: hand-pinned stories, stories carrying a
picture someone chose, and a story going out within ten minutes of the run
(the new frame is not on Pages yet). Before this the frame was `<event id>.jpg`,
made once, and stories kept showing artwork that had been taken off the board.

| Tier | Stories |
|---|---|
| Marquee | 10: 26, 22 · 19, 15 · 11, 9 · 4, 2, 1, day of — 11 AM (2 · 2 · 2 · 4 per week; the 3 PM day-of story was dropped 2026-10-27) |
| One-time | 10: 26 · 19, 15 · 12, 9, 7 · 5, 2, 1, day of — 11 AM (1 · 2 · 3 · 4 per week) |
| Every week | 1: day of — 11 AM, every week (once a week, since 2026-10-26) |
| Launch | 2 days before + day before at 11 AM, day of at 3 PM and 7 PM |

Cancelled, Completed or Off events have their pending stories withdrawn on the
next run.

### When in the day they actually go out — `code/spread.py`

The slot times above (11 AM, 3 PM, 7 PM) are *earliest* times, not exact
ones. Since Oct 2026 the scheduler releases each slot-scheduled entry a
deterministic pseudo-random number of minutes after its slot — up to 2h30
after 11 AM, up to 2h after 3 PM and 7 PM, never later than 10 PM — and sends
at most one feed post and one story per platform per five-minute run, with a
25-minute gap between feed posts and 12 minutes between stories.

**Stories ignore the slot window** (since 2026-10-28): the day's stories on a
platform are spread evenly from about 8:30 AM to 7 PM, in a fixed
pseudo-random order with ±20 minutes of jitter, so five stories land roughly
every two and a half hours from breakfast to the evening. A story can go out
before its nominal 11 AM. A lone story goes out around noon. So a day
with four events reads as someone posting through the afternoon, not four
flyers at 11:00 sharp. The delay is a hash of the event + day + slot, so it
never drifts between runs and needs nothing stored; the Facebook mirror keeps
the same delay as its Instagram post. Hand-scheduled posts (no slot) still go
at their exact minute, and `"spread": false` on an entry opts it out. The
queue file keeps the slot time in `scheduled_for_utc`; the scheduler stamps
the computed minute into `release_at_utc`, which the dashboard shows, and the
actual send time is in `posted_at`.

## 3. The Monday round-up — `code/build_week_carousel.py`

One carousel every Monday morning carrying the whole week's flyers, with the
week written out in the caption. Queued by `.github/workflows/week-carousel.yml`
on Mondays at 9am PT for an 11am post.

This is what makes tier 3 possible. It is also the best-performing shape
available: a carousel takes roughly nine times the saves of a single image,
and a what's-on post is exactly the kind of thing people save.

Capped at 10 slides (Meta's limit). Events past the cap, or with no flyer,
still get their line in the caption — a busy week loses a picture, never a
listing.

Preview before it posts: `python code/build_week_carousel.py --dry-run`

**Not built yet:** the summary card Pedro asked for as slide 1 — the week
written out as an image. That needs something to render it; Canva is the
obvious candidate since the account already has it.

## Formats

`process_queue.py` posts whichever the entry carries:

| Entry field | Becomes |
|---|---|
| `image_url` | a photo (both platforms) |
| `image_urls` (list) | IG carousel · FB multi-photo |
| `video_url` | IG Reel · FB Page video |

**Reels are worth three flyers.** Median reach in 2026: Reels 505, photos 175.
Reel output fell to zero in August, which tracks the reach decline about as
closely as the volume increase does. Every event should get one, in its final
week.

⚠️ **Music:** Meta's publishing API has no access to Instagram's licensed
music library — that only exists inside the app. Audio must be baked into the
file, and baked-in commercial music on a business account is what Rights
Manager mutes. Original or licensed audio only, or post that one by hand.
