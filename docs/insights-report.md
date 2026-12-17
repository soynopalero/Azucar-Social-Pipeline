# Azúcar — real engagement report

_Generated 2026-12-17 10:16 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **24** published posts with metrics, of 135 marked posted in the queue
- **1963** Instagram posts and **8561** Facebook posts on file
- **87** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 3 | 434 | 3.7% |
| 5-9 posts | 4 | 304 (-30%) | 2.9% |
| 10-19 posts | 17 | 265 (-39%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 3 posts in the quietest bucket._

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
| instagram | 24 | 276 | 2.2% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 24 | 276 | 2.2% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 12 | 284 | 2.3% |
| morning | 9 | 264 | 2.6% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 6 | 392 | 1.5% |
| Tuesday | 5 | 347 | 3.5% |
| Thursday | 3 | 264 | 0.8% |
| Sunday | 3 | 215 | 2.3% |
| Wednesday | 3 | 206 | 1.9% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 4 | 403 | 4.9% |
| cadence_ugly_sweater_kareoke | 4 | 228 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 664 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 645 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 465 | 3.2% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 443 | 1.6% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 434 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 367 | 3.5% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 347 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 341 | 2.6% | instagram | Dec 14, 11:00 | Imagina esto: luces moradas, música bajita, y una reina gritando '¡El  |
| 331 | 6.6% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 103 | 0.0% | instagram | Dec 16, 19:00 | Here's the lineup for your Wednesday: ugly sweaters, Alejandro on the  |
| 168 | 5.4% | instagram | Dec 15, 11:00 | 📋 Quick rundown before your calendar fills up — A Very Un-Merry Christ |
| 180 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 182 | 2.2% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 186 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |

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

