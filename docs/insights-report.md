# Azúcar — real engagement report

_Generated 2026-12-07 18:53 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **24** published posts with metrics, of 164 marked posted in the queue
- **1940** Instagram posts and **8529** Facebook posts on file
- **79** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 5-9 posts | 13 | 451 | 3.4% |
| 10-19 posts | 11 | 283 (-37%) | 1.5% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 13 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,080 |
| 20:00 | 1,079 |
| 18:00 | 1,073 |
| 17:00 | 1,064 |
| 16:00 | 1,057 |
| 15:00 | 1,049 |
| 14:00 | 1,032 |
| 13:00 | 1,030 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 24 | 301 | 2.1% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 24 | 301 | 2.1% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 9 | 476 | 2.6% |
| evening | 15 | 296 | 2.0% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 513 | 4.4% |
| Tuesday | 3 | 296 | 1.4% |
| Sunday | 4 | 284 | 2.1% |
| Thursday | 3 | 275 | 3.3% |
| Saturday | 4 | 264 | 2.1% |
| Wednesday | 3 | 221 | 1.8% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_speed_friending_with_rosie_and_michael | 4 | 629 | 2.5% |
| cadence_my_little_drag_show | 4 | 474 | 6.9% |
| cadence_drag_me_to_christmas | 5 | 320 | 2.0% |
| cadence_build_your_own_carabiner_night | 5 | 222 | 0.9% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,103 | 2.8% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 1,034 | 3.4% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 782 | 1.5% | instagram | Dec 01, 11:00 | PJs on, walls down 🎄 Speed Friending is crashing into the Ranchero Roo |
| 654 | 9.3% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 630 | 4.4% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 513 | 7.8% | instagram | Nov 30, 11:00 | Glitter in the air, bass in your chest, and cake frosting flying somew |
| 498 | 11.8% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 476 | 5.0% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 451 | 6.0% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |
| 425 | 3.8% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 106 | 0.9% | instagram | Dec 07, 11:00 | You don't need a green thumb to belong at this one 🌵💚 Christmas Plant  |
| 117 | 0.9% | instagram | Dec 06, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |
| 134 | 2.2% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 144 | 0.7% | instagram | Dec 06, 19:00 | Bring your mess, bring your magic, bring whoever you want — the Ranche |
| 196 | 2.6% | instagram | Dec 03, 11:00 | Picture it 🎄 Soft holiday lights, a table full of beads and little sil |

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

