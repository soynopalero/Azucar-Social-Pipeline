# Azúcar — real engagement report

_Generated 2026-12-26 10:01 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **21** published posts with metrics, of 132 marked posted in the queue
- **1982** Instagram posts and **8597** Facebook posts on file
- **96** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 2 | 534 | 1.8% |
| 5-9 posts | 8 | 354 (-34%) | 2.0% |
| 10-19 posts | 11 | 214 (-60%) | 1.1% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 2 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,082 |
| 20:00 | 1,081 |
| 18:00 | 1,076 |
| 17:00 | 1,068 |
| 16:00 | 1,061 |
| 15:00 | 1,054 |
| 14:00 | 1,036 |
| 13:00 | 1,035 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 21 | 275 | 1.4% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 21 | 275 | 1.4% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 10 | 264 | 1.2% |
| morning | 6 | 258 | 2.5% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 520 | 1.5% |
| Tuesday | 4 | 302 | 1.8% |
| Thursday | 4 | 250 | 1.5% |
| Saturday | 3 | 240 | 0.7% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_rope_jam | 4 | 460 | 1.4% |
| cadence_vida_amore_divas_show___red_party | 6 | 290 | 1.4% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 695 | 1.4% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 548 | 1.5% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 520 | 10.8% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 408 | 4.7% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 372 | 2.2% | instagram | Dec 16, 11:00 | 🚨 ROPE JAM IS COMING 🚨 |
| 365 | 1.6% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 343 | 1.2% | instagram | Dec 14, 19:00 | ESTE SÁBADO NOS VESTIMOS DE ROJO ❤️‍🔥 Ya casi: Vida Amore Divas Show p |
| 313 | 2.9% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 296 | 0.7% | instagram | Dec 10, 19:00 | FALTAN 9 DÍAS Y YA SE SIENTE 🌹🔥 Vida Amore Divas Show trae la Red Part |
| 284 | 0.7% | instagram | Dec 19, 19:00 | 🚨 ÚLTIMA DEL AÑO Y VIENE EN ROJO 🚨 Azucar se pinta de rojo para cerrar |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 149 | 1.3% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 151 | 6.0% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 193 | 1.6% | instagram | Dec 19, 11:00 | 🚨 ES HOY. ES HOY. ES HOY. 🚨 Esta noche Azucar se pinta de rojo: Vida A |
| 197 | 2.0% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |
| 202 | 0.0% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |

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

