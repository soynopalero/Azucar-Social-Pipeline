# Azúcar — real engagement report

_Generated 2026-12-10 22:26 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **28** published posts with metrics, of 183 marked posted in the queue
- **1949** Instagram posts and **8541** Facebook posts on file
- **81** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 2 | 734 | 3.6% |
| 5-9 posts | 9 | 329 (-55%) | 2.3% |
| 10-19 posts | 17 | 250 (-66%) | 1.8% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 2 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,081 |
| 20:00 | 1,080 |
| 18:00 | 1,074 |
| 17:00 | 1,065 |
| 16:00 | 1,058 |
| 15:00 | 1,050 |
| 14:00 | 1,033 |
| 13:00 | 1,031 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 28 | 274 | 1.9% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 28 | 274 | 1.9% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 15 | 305 | 1.8% |
| morning | 11 | 250 | 2.9% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 596 | 1.8% |
| Sunday | 4 | 314 | 2.0% |
| Tuesday | 6 | 288 | 1.7% |
| Saturday | 3 | 228 | 1.9% |
| Wednesday | 3 | 228 | 2.1% |
| Thursday | 5 | 151 | 2.3% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_speed_friending_with_rosie_and_michael | 4 | 634 | 2.5% |
| cadence_drag_me_to_christmas | 5 | 354 | 2.0% |
| cadence_build_your_own_carabiner_night | 5 | 228 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,108 | 2.9% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 1,038 | 3.4% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 783 | 1.5% | instagram | Dec 01, 11:00 | PJs on, walls down 🎄 Speed Friending is crashing into the Ranchero Roo |
| 656 | 9.5% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 630 | 4.4% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 596 | 1.7% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 485 | 4.9% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 429 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 354 | 2.0% | instagram | Dec 05, 19:00 | Feathers, drama, pure Tri-Cities talent 🪶🎄 Tahboo is bringing that unm |
| 329 | 1.8% | instagram | Nov 30, 19:00 | She's bringing Big Grrrl energy straight to Pasco 🔥🎄 Jayla Rose, speci |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 63 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 114 | 1.8% | instagram | Dec 10, 19:00 | FALTAN 9 DÍAS Y YA SE SIENTE 🌹🔥 Vida Amore Divas Show trae la Red Part |
| 151 | 4.6% | instagram | Dec 10, 11:00 | 🎄🖤 Santa's dead, long live the eyeliner tears. Revolutionary Riot Prod |
| 159 | 1.9% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 166 | 0.6% | instagram | Dec 06, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |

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

