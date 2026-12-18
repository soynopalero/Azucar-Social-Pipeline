# Azúcar — real engagement report

_Generated 2026-12-18 10:04 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **23** published posts with metrics, of 133 marked posted in the queue
- **1965** Instagram posts and **8563** Facebook posts on file
- **88** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 2 | 546 | 6.6% |
| 5-9 posts | 5 | 338 (-38%) | 2.5% |
| 10-19 posts | 16 | 269 (-51%) | 2.0% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 2 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,082 |
| 20:00 | 1,080 |
| 18:00 | 1,075 |
| 17:00 | 1,067 |
| 16:00 | 1,061 |
| 15:00 | 1,053 |
| 14:00 | 1,034 |
| 13:00 | 1,033 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 23 | 294 | 2.2% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 23 | 294 | 2.2% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 11 | 324 | 2.2% |
| morning | 8 | 302 | 3.0% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 471 | 1.5% |
| Tuesday | 5 | 353 | 3.5% |
| Wednesday | 3 | 259 | 1.9% |
| Sunday | 3 | 226 | 2.2% |
| Thursday | 4 | 206 | 2.0% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 5 | 418 | 3.2% |
| cadence_vida_amore_divas_show___red_party | 4 | 282 | 1.5% |
| cadence_ugly_sweater_kareoke | 4 | 236 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 671 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 649 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 471 | 1.5% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 470 | 3.2% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 435 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 418 | 2.6% | instagram | Dec 14, 11:00 | Imagina esto: luces moradas, música bajita, y una reina gritando '¡El  |
| 369 | 3.5% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 353 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 338 | 6.5% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 120 | 3.3% | instagram | Dec 17, 19:00 | ¿YA TIENES TU ROJO LISTO? 🔴✨ Faltan 2 días para la Red Party de Vida A |
| 136 | 0.0% | instagram | Dec 16, 19:00 | Here's the lineup for your Wednesday: ugly sweaters, Alejandro on the  |
| 146 | 0.7% | instagram | Dec 17, 19:00 | Come as you are, mijo — esta noche es para everybody. 💜 Sex-Ed Lotería |
| 184 | 4.9% | instagram | Dec 15, 11:00 | 📋 Quick rundown before your calendar fills up — A Very Un-Merry Christ |
| 191 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |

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

