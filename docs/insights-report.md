# Azúcar — real engagement report

_Generated 2026-12-11 22:25 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **26** published posts with metrics, of 167 marked posted in the queue
- **1951** Instagram posts and **8544** Facebook posts on file
- **82** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 4 | 530 | 4.1% |
| 5-9 posts | 8 | 256 (-52%) | 1.2% |
| 10-19 posts | 14 | 210 (-60%) | 1.8% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 4 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,081 |
| 20:00 | 1,081 |
| 18:00 | 1,074 |
| 17:00 | 1,066 |
| 16:00 | 1,059 |
| 15:00 | 1,050 |
| 14:00 | 1,033 |
| 13:00 | 1,031 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 26 | 256 | 1.8% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 26 | 256 | 1.8% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 15 | 276 | 1.6% |
| morning | 9 | 235 | 2.9% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 611 | 1.8% |
| Tuesday | 5 | 302 | 1.7% |
| Wednesday | 3 | 235 | 1.9% |
| Saturday | 3 | 229 | 1.9% |
| Sunday | 3 | 206 | 0.6% |
| Thursday | 4 | 204 | 1.6% |
| Friday | 3 | 93 | 1.2% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_drag_me_to_christmas | 5 | 354 | 2.0% |
| cadence_build_your_own_carabiner_night | 5 | 229 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,110 | 2.9% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 657 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 630 | 4.4% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 611 | 1.6% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 430 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 404 | 3.5% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 354 | 2.0% | instagram | Dec 05, 19:00 | Feathers, drama, pure Tri-Cities talent 🪶🎄 Tahboo is bringing that unm |
| 330 | 1.8% | instagram | Nov 30, 19:00 | She's bringing Big Grrrl energy straight to Pasco 🔥🎄 Jayla Rose, speci |
| 322 | 3.7% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 302 | 1.3% | instagram | Dec 01, 19:00 | Mark it down 🚨 Build Your Own Carabiner Night is coming to Azucar and  |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 85 | 1.2% | instagram | Dec 11, 19:00 | Picture the room: string lights buzzing red and green, somebody's gran |
| 93 | 1.1% | instagram | Dec 11, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 118 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 161 | 1.9% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 173 | 0.6% | instagram | Dec 06, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |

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

