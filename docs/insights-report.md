# Azúcar — real engagement report

_Generated 2026-12-25 11:18 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **24** published posts with metrics, of 141 marked posted in the queue
- **1981** Instagram posts and **8596** Facebook posts on file
- **95** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 3 | 368 | 1.9% |
| 5-9 posts | 10 | 325 (-12%) | 2.5% |
| 10-19 posts | 11 | 187 (-49%) | 1.1% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 3 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,083 |
| 20:00 | 1,081 |
| 18:00 | 1,076 |
| 17:00 | 1,068 |
| 16:00 | 1,061 |
| 15:00 | 1,054 |
| 14:00 | 1,036 |
| 13:00 | 1,034 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 24 | 260 | 1.6% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 24 | 260 | 1.6% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 8 | 267 | 3.1% |
| evening | 11 | 258 | 1.4% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 5 | 506 | 1.5% |
| Sunday | 3 | 258 | 1.4% |
| Tuesday | 5 | 256 | 1.7% |
| Thursday | 5 | 241 | 2.5% |
| Saturday | 3 | 224 | 0.7% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_rope_jam | 4 | 457 | 1.5% |
| cadence_vida_amore_divas_show___red_party | 6 | 283 | 1.4% |
| cadence_a_very_un_merry_christmas | 4 | 257 | 2.6% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 693 | 1.4% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 546 | 1.5% | instagram | Dec 14, 19:00 | Here's what you need to know. 🪢 |
| 506 | 10.3% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 403 | 4.7% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 368 | 2.2% | instagram | Dec 16, 11:00 | 🚨 ROPE JAM IS COMING 🚨 |
| 363 | 1.7% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 342 | 1.2% | instagram | Dec 14, 19:00 | ESTE SÁBADO NOS VESTIMOS DE ROJO ❤️‍🔥 Ya casi: Vida Amore Divas Show p |
| 308 | 2.9% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 295 | 0.7% | instagram | Dec 10, 19:00 | FALTAN 9 DÍAS Y YA SE SIENTE 🌹🔥 Vida Amore Divas Show trae la Red Part |
| 278 | 3.2% | instagram | Dec 10, 11:00 | 🎄🖤 Santa's dead, long live the eyeliner tears. Revolutionary Riot Prod |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 101 | 4.0% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 143 | 1.4% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 155 | 0.0% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |
| 174 | 1.7% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |
| 185 | 1.6% | instagram | Dec 19, 11:00 | 🚨 ES HOY. ES HOY. ES HOY. 🚨 Esta noche Azucar se pinta de rojo: Vida A |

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

