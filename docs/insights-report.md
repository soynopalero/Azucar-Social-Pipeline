# Azúcar — real engagement report

_Generated 2026-12-19 09:36 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **21** published posts with metrics, of 122 marked posted in the queue
- **1966** Instagram posts and **8578** Facebook posts on file
- **89** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 3 | 342 | 6.4% |
| 5-9 posts | 5 | 280 (-18%) | 2.8% |
| 10-19 posts | 13 | 288 (-16%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 3 posts in the quietest bucket._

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
| 13:00 | 1,033 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 21 | 288 | 2.2% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 21 | 288 | 2.2% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 10 | 318 | 1.8% |
| morning | 7 | 288 | 3.3% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 499 | 1.5% |
| Tuesday | 4 | 356 | 4.0% |
| Wednesday | 3 | 288 | 1.7% |
| Thursday | 4 | 226 | 2.2% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 5 | 438 | 3.2% |
| cadence_vida_amore_divas_show___red_party | 4 | 296 | 1.5% |
| cadence_ugly_sweater_kareoke | 4 | 242 | 0.7% |
| cadence_a_very_un_merry_christmas | 4 | 222 | 3.1% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 681 | 1.5% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 499 | 1.4% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 475 | 3.2% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 438 | 2.5% | instagram | Dec 14, 11:00 | Imagina esto: luces moradas, música bajita, y una reina gritando '¡El  |
| 373 | 3.5% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 361 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 350 | 4.6% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 342 | 6.4% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 312 | 1.3% | instagram | Dec 14, 19:00 | ESTE SÁBADO NOS VESTIMOS DE ROJO ❤️‍🔥 Ya casi: Vida Amore Divas Show p |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 171 | 0.0% | instagram | Dec 16, 19:00 | Here's the lineup for your Wednesday: ugly sweaters, Alejandro on the  |
| 178 | 2.8% | instagram | Dec 18, 19:00 | ⚡ All eyes on the yellow wig — Stupid is pulling up as special guest f |
| 180 | 3.3% | instagram | Dec 17, 19:00 | ¿YA TIENES TU ROJO LISTO? 🔴✨ Faltan 2 días para la Red Party de Vida A |
| 182 | 1.1% | instagram | Dec 17, 19:00 | Come as you are, mijo — esta noche es para everybody. 💜 Sex-Ed Lotería |
| 200 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |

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

