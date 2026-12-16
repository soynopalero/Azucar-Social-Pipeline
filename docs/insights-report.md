# Azúcar — real engagement report

_Generated 2026-12-16 13:35 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **24** published posts with metrics, of 137 marked posted in the queue
- **1962** Instagram posts and **8559** Facebook posts on file
- **86** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 4 | 308 | 2.9% |
| 5-9 posts | 3 | 275 (-11%) | 2.5% |
| 10-19 posts | 17 | 260 (-16%) | 1.8% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 4 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,082 |
| 20:00 | 1,080 |
| 18:00 | 1,075 |
| 17:00 | 1,067 |
| 16:00 | 1,060 |
| 15:00 | 1,052 |
| 14:00 | 1,034 |
| 13:00 | 1,033 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 24 | 261 | 2.2% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 24 | 261 | 2.2% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 12 | 268 | 2.3% |
| morning | 9 | 227 | 3.1% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 5 | 340 | 3.6% |
| Monday | 6 | 324 | 1.7% |
| Wednesday | 3 | 260 | 1.5% |
| Thursday | 3 | 260 | 0.8% |
| Sunday | 3 | 206 | 2.4% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 4 | 394 | 5.0% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 656 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 642 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 459 | 3.3% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 434 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 397 | 1.8% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 361 | 3.6% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 340 | 1.8% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 329 | 6.7% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 275 | 2.5% | instagram | Dec 11, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 6 | 0.0% | instagram | Dec 16, 11:00 | 🚨 ROPE JAM IS COMING 🚨 |
| 138 | 6.5% | instagram | Dec 15, 11:00 | 📋 Quick rundown before your calendar fills up — A Very Un-Merry Christ |
| 176 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 178 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |
| 182 | 2.2% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |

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

