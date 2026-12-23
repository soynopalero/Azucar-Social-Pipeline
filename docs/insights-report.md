# Azúcar — real engagement report

_Generated 2026-12-23 11:32 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **30** published posts with metrics, of 158 marked posted in the queue
- **1977** Instagram posts and **8591** Facebook posts on file
- **93** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 4 | 416 | 4.7% |
| 5-9 posts | 8 | 276 (-34%) | 2.0% |
| 10-19 posts | 18 | 244 (-41%) | 1.6% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 4 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,083 |
| 20:00 | 1,081 |
| 18:00 | 1,076 |
| 17:00 | 1,068 |
| 16:00 | 1,061 |
| 15:00 | 1,054 |
| 14:00 | 1,035 |
| 13:00 | 1,034 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 30 | 276 | 1.9% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 30 | 276 | 1.9% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 10 | 312 | 3.3% |
| evening | 15 | 252 | 1.4% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 7 | 465 | 2.4% |
| Wednesday | 3 | 346 | 2.3% |
| Tuesday | 6 | 306 | 2.8% |
| Thursday | 4 | 250 | 1.8% |
| Saturday | 4 | 232 | 1.3% |
| Sunday | 4 | 231 | 1.4% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_sex_ed_loteria_con_las_reinas | 5 | 460 | 3.1% |
| cadence_rope_jam | 4 | 446 | 1.5% |
| cadence_vida_amore_divas_show___red_party | 6 | 276 | 1.4% |
| cadence_ugly_sweater_kareoke | 4 | 259 | 0.7% |
| cadence_a_very_un_merry_christmas | 4 | 250 | 2.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 693 | 1.4% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 537 | 1.5% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 485 | 3.1% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 465 | 11.0% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 460 | 2.4% | instagram | Dec 14, 11:00 | Imagina esto: luces moradas, música bajita, y una reina gritando '¡El  |
| 391 | 4.9% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 384 | 3.4% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 363 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 355 | 2.3% | instagram | Dec 16, 11:00 | 🚨 ROPE JAM IS COMING 🚨 |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 131 | 2.3% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |
| 132 | 1.5% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 172 | 1.7% | instagram | Dec 19, 11:00 | 🚨 ES HOY. ES HOY. ES HOY. 🚨 Esta noche Azucar se pinta de rojo: Vida A |
| 175 | 1.1% | instagram | Dec 22, 19:00 | Picture it: the Lounge glowing green and gold like a loading screen, c |
| 202 | 0.5% | instagram | Dec 19, 19:00 | Feel that? That's anticipation. 🪢✨ |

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

