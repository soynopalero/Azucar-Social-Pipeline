# Azúcar — real engagement report

_Generated 2026-12-29 12:40 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **16** published posts with metrics, of 109 marked posted in the queue
- **1990** Instagram posts and **8618** Facebook posts on file
- **99** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 1 | 419 | 4.8% |
| 5-9 posts | 7 | 226 (-46%) | 2.7% |
| 10-19 posts | 8 | 268 (-36%) | 1.8% |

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
| instagram | 16 | 266 | 2.0% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 16 | 266 | 2.0% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 7 | 267 | 2.7% |
| evening | 9 | 264 | 1.8% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 3 | 264 | 1.7% |
| Monday | 4 | 251 | 2.9% |
| Sunday | 3 | 226 | 2.2% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 568 | 10.0% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 419 | 4.8% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 337 | 2.7% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 326 | 1.8% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 321 | 0.9% | instagram | Dec 24, 19:00 | 🫶 No Christmas Eve plans? No family drama you feel like dealing with?  |
| 302 | 2.6% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 268 | 0.4% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |
| 267 | 1.9% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |
| 264 | 3.8% | instagram | Dec 27, 19:00 | Come as you are, leave as part of the family 💖 Drag Race church doesn' |
| 264 | 0.8% | instagram | Dec 22, 19:00 | Picture it: the Lounge glowing green and gold like a loading screen, c |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 146 | 0.7% | instagram | Dec 28, 19:00 | Come as the jury. Leave as family. 💛👑 This courtroom doesn't care what |
| 165 | 3.0% | instagram | Dec 28, 11:00 | 2026 is pulling up and Azucar is throwing the door wide open 🎉 |
| 169 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 195 | 5.1% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 226 | 2.2% | instagram | Dec 27, 19:00 | Save the date 📌 Sunday Smash Down lands at Azucar's Lounge on Sunday,  |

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

