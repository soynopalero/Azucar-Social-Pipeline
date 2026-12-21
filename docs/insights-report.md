# Azúcar — real engagement report

_Generated 2026-12-21 13:31 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **28** published posts with metrics, of 142 marked posted in the queue
- **1975** Instagram posts and **8588** Facebook posts on file
- **91** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 4 | 412 | 4.8% |
| 5-9 posts | 8 | 239 (-42%) | 2.1% |
| 10-19 posts | 16 | 236 (-43%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 4 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,083 |
| 20:00 | 1,081 |
| 18:00 | 1,076 |
| 17:00 | 1,068 |
| 16:00 | 1,061 |
| 15:00 | 1,053 |
| 14:00 | 1,035 |
| 13:00 | 1,034 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 28 | 258 | 2.0% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 28 | 258 | 2.0% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 10 | 256 | 3.4% |
| evening | 13 | 243 | 1.4% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 7 | 455 | 2.4% |
| Tuesday | 4 | 370 | 4.1% |
| Wednesday | 3 | 333 | 1.8% |
| Thursday | 4 | 243 | 1.9% |
| Saturday | 4 | 200 | 1.4% |
| Sunday | 4 | 197 | 1.6% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 5 | 455 | 3.1% |
| cadence_rope_jam | 4 | 430 | 1.4% |
| cadence_vida_amore_divas_show___red_party | 6 | 257 | 1.4% |
| cadence_ugly_sweater_kareoke | 4 | 252 | 0.7% |
| cadence_a_very_un_merry_christmas | 4 | 242 | 2.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 690 | 1.4% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 526 | 1.3% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 480 | 3.1% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 455 | 2.4% | instagram | Dec 14, 11:00 | Imagina esto: luces moradas, música bajita, y una reina gritando '¡El  |
| 381 | 4.7% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 377 | 3.4% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 362 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 343 | 6.4% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 333 | 1.8% | instagram | Dec 16, 11:00 | 🚨 ROPE JAM IS COMING 🚨 |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 54 | 7.4% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 84 | 25.0% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 100 | 2.0% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 155 | 1.9% | instagram | Dec 19, 11:00 | 🚨 ES HOY. ES HOY. ES HOY. 🚨 Esta noche Azucar se pinta de rojo: Vida A |
| 170 | 0.6% | instagram | Dec 19, 19:00 | Feel that? That's anticipation. 🪢✨ |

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

