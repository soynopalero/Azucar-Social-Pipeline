# Azúcar — real engagement report

_Generated 2026-12-31 12:28 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **21** published posts with metrics, of 145 marked posted in the queue
- **1995** Instagram posts and **8626** Facebook posts on file
- **101** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 1 | 420 | 4.8% |
| 5-9 posts | 7 | 251 (-40%) | 2.6% |
| 10-19 posts | 13 | 283 (-33%) | 1.8% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 1 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,084 |
| 20:00 | 1,082 |
| 18:00 | 1,077 |
| 17:00 | 1,069 |
| 16:00 | 1,062 |
| 15:00 | 1,055 |
| 14:00 | 1,037 |
| 13:00 | 1,035 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 21 | 283 | 2.5% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 21 | 283 | 2.5% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 10 | 293 | 1.9% |
| morning | 9 | 199 | 2.6% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 4 | 280 | 2.8% |
| Tuesday | 6 | 277 | 2.1% |
| Sunday | 3 | 251 | 2.0% |
| Wednesday | 3 | 249 | 4.0% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 693 | 7.2% | instagram | Dec 29, 17:11 | The disco ball is already spinning and 2027 hasn't even dropped yet ✨🪩 |
| 572 | 10.3% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 420 | 4.8% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 342 | 2.6% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 342 | 1.8% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 331 | 0.9% | instagram | Dec 24, 19:00 | 🫶 No Christmas Eve plans? No family drama you feel like dealing with?  |
| 321 | 2.5% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 303 | 3.3% | instagram | Dec 27, 19:00 | Come as you are, leave as part of the family 💖 Drag Race church doesn' |
| 286 | 0.3% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |
| 285 | 1.8% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 165 | 3.0% | instagram | Dec 28, 11:00 | 2026 is pulling up and Azucar is throwing the door wide open 🎉 |
| 173 | 4.0% | instagram | Dec 30, 11:00 | This one's for everybody — the first-timer who's never held a paintbru |
| 173 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 199 | 5.0% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 199 | 0.5% | instagram | Dec 29, 11:00 | 🫶 You don't need pipes. You don't need an outfit. You just need to sho |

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

