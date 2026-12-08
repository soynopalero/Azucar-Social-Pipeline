# Azúcar — real engagement report

_Generated 2026-12-08 15:59 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **28** published posts with metrics, of 182 marked posted in the queue
- **1944** Instagram posts and **8534** Facebook posts on file
- **79** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 5-9 posts | 12 | 465 | 3.6% |
| 10-19 posts | 16 | 223 (-52%) | 1.5% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 12 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,080 |
| 20:00 | 1,079 |
| 18:00 | 1,074 |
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
| instagram | 28 | 293 | 2.0% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 28 | 293 | 2.0% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 16 | 308 | 1.9% |
| morning | 11 | 226 | 2.9% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 6 | 492 | 3.2% |
| Sunday | 4 | 298 | 2.1% |
| Thursday | 3 | 279 | 3.2% |
| Saturday | 4 | 272 | 2.0% |
| Wednesday | 3 | 223 | 1.8% |
| Tuesday | 6 | 192 | 1.4% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_speed_friending_with_rosie_and_michael | 4 | 631 | 2.5% |
| cadence_my_little_drag_show | 4 | 476 | 6.9% |
| cadence_drag_me_to_christmas | 5 | 323 | 1.9% |
| cadence_build_your_own_carabiner_night | 5 | 226 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,107 | 2.9% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 1,036 | 3.4% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 783 | 1.5% | instagram | Dec 01, 11:00 | PJs on, walls down 🎄 Speed Friending is crashing into the Ranchero Roo |
| 654 | 9.5% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 630 | 4.4% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 517 | 7.7% | instagram | Nov 30, 11:00 | Glitter in the air, bass in your chest, and cake frosting flying somew |
| 500 | 11.8% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 479 | 5.0% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 466 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 451 | 6.0% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 66 | 0.0% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 99 | 5.1% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 107 | 3.7% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 135 | 0.7% | instagram | Dec 06, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |
| 138 | 0.7% | instagram | Dec 07, 11:00 | You don't need a green thumb to belong at this one 🌵💚 Christmas Plant  |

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

