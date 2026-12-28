# Azúcar — real engagement report

_Generated 2026-12-28 15:16 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **15** published posts with metrics, of 101 marked posted in the queue
- **1988** Instagram posts and **8611** Facebook posts on file
- **98** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 1 | 418 | 4.8% |
| 5-9 posts | 6 | 218 (-48%) | 2.6% |
| 10-19 posts | 8 | 262 (-37%) | 1.6% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 1 posts in the quietest bucket._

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
| instagram | 15 | 261 | 1.9% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 15 | 261 | 1.9% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 8 | 275 | 2.1% |
| morning | 7 | 257 | 1.9% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 3 | 335 | 2.7% |
| Tuesday | 3 | 262 | 1.7% |
| Sunday | 3 | 200 | 2.5% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 560 | 10.2% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 418 | 4.8% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 335 | 2.7% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 317 | 1.6% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 303 | 1.0% | instagram | Dec 24, 19:00 | 🫶 No Christmas Eve plans? No family drama you feel like dealing with?  |
| 288 | 2.8% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 262 | 0.8% | instagram | Dec 22, 19:00 | Picture it: the Lounge glowing green and gold like a loading screen, c |
| 261 | 0.4% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |
| 257 | 1.9% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |
| 235 | 3.8% | instagram | Dec 27, 19:00 | Come as you are, leave as part of the family 💖 Drag Race church doesn' |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 59 | 1.7% | instagram | Dec 28, 11:00 | 2026 is pulling up and Azucar is throwing the door wide open 🎉 |
| 166 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 190 | 5.3% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 200 | 2.5% | instagram | Dec 27, 19:00 | Save the date 📌 Sunday Smash Down lands at Azucar's Lounge on Sunday,  |
| 234 | 1.7% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |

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

