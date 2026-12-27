# Azúcar — real engagement report

_Generated 2026-12-27 10:26 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **13** published posts with metrics, of 96 marked posted in the queue
- **1985** Instagram posts and **8601** Facebook posts on file
- **97** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 1 | 414 | 4.6% |
| 5-9 posts | 2 | 434 (+5%) | 6.6% |
| 10-19 posts | 10 | 238 (-43%) | 1.6% |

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
| instagram | 13 | 255 | 1.8% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 13 | 255 | 1.8% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 7 | 283 | 1.8% |
| morning | 6 | 224 | 2.6% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 3 | 255 | 1.8% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 543 | 10.5% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 414 | 4.6% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 326 | 2.8% | instagram | Dec 21, 11:00 | ✨ Picture it: twinkle lights bouncing off glassware, a cocktail sweati |
| 293 | 1.4% | instagram | Dec 20, 19:00 | Mark your calendars, Kings are coming back to Azucar. 👑🔥 Night of King |
| 286 | 0.7% | instagram | Dec 24, 19:00 | 🫶 No Christmas Eve plans? No family drama you feel like dealing with?  |
| 283 | 1.8% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 255 | 0.8% | instagram | Dec 22, 19:00 | Picture it: the Lounge glowing green and gold like a loading screen, c |
| 243 | 0.4% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |
| 232 | 3.4% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 217 | 1.8% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 160 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 179 | 5.6% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |
| 205 | 2.4% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |
| 217 | 1.8% | instagram | Dec 22, 19:00 | New year, new charm game. 🔑✨ Jayme's taking over the Lounge for a buil |
| 232 | 3.4% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |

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

