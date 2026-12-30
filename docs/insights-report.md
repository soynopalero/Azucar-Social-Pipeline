# Azúcar — real engagement report

_Generated 2026-12-30 12:06 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **20** published posts with metrics, of 131 marked posted in the queue
- **1994** Instagram posts and **8622** Facebook posts on file
- **100** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 1 | 420 | 4.8% |
| 5-9 posts | 8 | 222 (-47%) | 2.8% |
| 10-19 posts | 11 | 276 (-34%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 1 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,083 |
| 20:00 | 1,081 |
| 18:00 | 1,076 |
| 17:00 | 1,069 |
| 16:00 | 1,061 |
| 15:00 | 1,054 |
| 14:00 | 1,037 |
| 13:00 | 1,035 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 20 | 272 | 1.9% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 20 | 272 | 1.9% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 10 | 280 | 1.7% |
| morning | 8 | 237 | 2.2% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 4 | 270 | 2.8% |
| Tuesday | 6 | 255 | 1.5% |
| Sunday | 3 | 244 | 2.0% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 604 | 7.5% | instagram | Dec 29, 17:11 | The disco ball is already spinning and 2027 hasn't even dropped yet ✨🪩 |
| 572 | 10.3% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 420 | 4.8% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 341 | 2.6% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 340 | 1.8% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 328 | 0.9% | instagram | Dec 24, 19:00 | 🫶 No Christmas Eve plans? No family drama you feel like dealing with?  |
| 316 | 2.5% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 291 | 3.4% | instagram | Dec 27, 19:00 | Come as you are, leave as part of the family 💖 Drag Race church doesn' |
| 277 | 1.8% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |
| 276 | 0.4% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 56 | 3.6% | instagram | Dec 30, 10:00 | Año Nuevo, fiesta grande 🎉🥂 |
| 164 | 0.6% | instagram | Dec 29, 11:00 | 🫶 You don't need pipes. You don't need an outfit. You just need to sho |
| 165 | 3.0% | instagram | Dec 28, 11:00 | 2026 is pulling up and Azucar is throwing the door wide open 🎉 |
| 170 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 198 | 5.1% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |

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

