# Azúcar — real engagement report

_Generated 2026-12-15 22:24 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **23** published posts with metrics, of 133 marked posted in the queue
- **1961** Instagram posts and **8556** Facebook posts on file
- **86** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 3 | 434 | 3.7% |
| 5-9 posts | 3 | 272 (-37%) | 2.6% |
| 10-19 posts | 17 | 256 (-41%) | 2.0% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 3 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,081 |
| 20:00 | 1,080 |
| 18:00 | 1,075 |
| 17:00 | 1,067 |
| 16:00 | 1,060 |
| 15:00 | 1,052 |
| 14:00 | 1,034 |
| 13:00 | 1,032 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 23 | 262 | 2.2% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 23 | 262 | 2.2% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 12 | 268 | 2.1% |
| morning | 8 | 243 | 3.0% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 5 | 337 | 2.2% |
| Monday | 6 | 294 | 1.8% |
| Thursday | 3 | 256 | 0.8% |
| Sunday | 3 | 201 | 2.0% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 4 | 392 | 5.0% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 654 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 639 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 455 | 3.3% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 434 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 361 | 3.6% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 350 | 2.0% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 337 | 1.5% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 329 | 6.7% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 272 | 2.6% | instagram | Dec 11, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 114 | 7.0% | instagram | Dec 15, 11:00 | 📋 Quick rundown before your calendar fills up — A Very Un-Merry Christ |
| 137 | 2.2% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 169 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |
| 174 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 178 | 2.2% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |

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

