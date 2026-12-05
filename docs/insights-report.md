# Azúcar — real engagement report

_Generated 2026-12-05 13:14 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **19** published posts with metrics, of 132 marked posted in the queue
- **1933** Instagram posts and **8519** Facebook posts on file
- **77** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 5-9 posts | 12 | 452 | 3.7% |
| 10-19 posts | 7 | 272 (-40%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 12 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,080 |
| 20:00 | 1,079 |
| 18:00 | 1,074 |
| 17:00 | 1,063 |
| 16:00 | 1,057 |
| 15:00 | 1,049 |
| 14:00 | 1,031 |
| 13:00 | 1,029 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 19 | 403 | 3.4% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 19 | 403 | 3.4% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 8 | 476 | 3.0% |
| evening | 11 | 292 | 3.4% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 4 | 554 | 6.4% |
| Tuesday | 3 | 272 | 1.5% |
| Thursday | 3 | 237 | 3.4% |
| Wednesday | 3 | 196 | 2.0% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_speed_friending_with_rosie_and_michael | 4 | 585 | 2.6% |
| cadence_my_little_drag_show | 4 | 462 | 7.2% |
| cadence_drag_me_to_christmas | 4 | 456 | 2.7% |
| cadence_build_your_own_carabiner_night | 4 | 242 | 1.1% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,021 | 3.4% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 704 | 1.7% | instagram | Dec 01, 11:00 | PJs on, walls down 🎄 Speed Friending is crashing into the Ranchero Roo |
| 699 | 3.4% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 647 | 9.1% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 621 | 4.5% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 493 | 12.0% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 486 | 8.2% | instagram | Nov 30, 11:00 | Glitter in the air, bass in your chest, and cake frosting flying somew |
| 466 | 5.2% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 438 | 6.2% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |
| 403 | 4.0% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 158 | 2.5% | instagram | Dec 03, 11:00 | Picture it 🎄 Soft holiday lights, a table full of beads and little sil |
| 187 | 1.6% | instagram | Dec 02, 11:00 | Blonde, bold, and ready to run the show 💥 Lylac is stepping into the h |
| 196 | 2.0% | instagram | Dec 02, 19:00 | Mic check, villancico style 🎤🎄 Alejandro's grabbing the mic first and  |
| 205 | 1.0% | instagram | Dec 04, 19:00 | Picture this: string lights glowing, pajama prints everywhere you look |
| 214 | 0.5% | instagram | Nov 28, 11:00 | Here's everything you need to know 📋 Azucar's Lounge is hosting Build  |

## Metrics this API version no longer returns

Listed so a missing number is never mistaken for a zero:

- `comments`
- `follows`
- `impressions`
- `likes`
- `plays`
- `post_clicks`
- `post_engaged_users`
- `post_impressions`
- `post_impressions_unique`
- `post_media_view`
- `post_reactions_by_type_total`
- `post_total_media_view_unique`
- `post_video_views`
- `profile_visits`
- `reach`
- `saved`
- `shares`
- `total_interactions`
- `views`

