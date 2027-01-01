# Azúcar — real engagement report

_Generated 2027-01-01 12:46 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **21** published posts with metrics, of 149 marked posted in the queue
- **1997** Instagram posts and **8628** Facebook posts on file
- **102** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 2 | 500 | 7.6% |
| 5-9 posts | 7 | 202 (-60%) | 1.9% |
| 10-19 posts | 12 | 289 (-42%) | 1.7% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 2 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,083 |
| 20:00 | 1,081 |
| 18:00 | 1,077 |
| 17:00 | 1,069 |
| 16:00 | 1,062 |
| 15:00 | 1,055 |
| 14:00 | 1,038 |
| 13:00 | 1,036 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 21 | 271 | 1.9% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 21 | 271 | 1.9% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| evening | 9 | 320 | 1.9% |
| morning | 10 | 206 | 1.5% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 6 | 300 | 2.0% |
| Wednesday | 3 | 288 | 3.3% |
| Sunday | 3 | 263 | 1.9% |
| Monday | 3 | 232 | 3.0% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_build_your_own_carabiner_night | 4 | 268 | 1.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 759 | 7.2% | instagram | Dec 29, 17:11 | The disco ball is already spinning and 2027 hasn't even dropped yet ✨🪩 |
| 580 | 10.3% | instagram | Dec 21, 11:00 | Brush in hand, barro in your heart. 🎨🟤 Thursday, Jayme & Alejandro are |
| 420 | 4.8% | instagram | Dec 15, 19:00 | 🚨 SHE'S BACK, HENNY 🚨 RuPaul's Drag Race Season 19 just dropped into t |
| 353 | 1.7% | instagram | Dec 25, 19:00 | ✨ Lights low, mic hot, glitter somewhere on the floor by 9PM. That's a |
| 333 | 2.4% | instagram | Dec 26, 19:00 | Picture it: soft lighting, brushes clinking against paint cups, the sm |
| 330 | 2.4% | instagram | Dec 29, 19:00 | This one's for everybody — bring your friends, your situationship, you |
| 320 | 3.1% | instagram | Dec 27, 19:00 | Come as you are, leave as part of the family 💖 Drag Race church doesn' |
| 319 | 4.4% | instagram | Dec 30, 10:00 | Año Nuevo, fiesta grande 🎉🥂 |
| 290 | 1.7% | instagram | Dec 26, 11:00 | Picture the table: little gold clips, tiny charms scattered everywhere |
| 288 | 0.3% | instagram | Dec 23, 11:00 | Gavel drops. Lights hit. The verdict? You're not ready. ⚖️✨ Picture it |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 36 | 0.0% | instagram | Jan 01, 11:00 | 📋 Everything you need to know before court's in session. The Hour of S |
| 123 | 0.0% | instagram | Dec 31, 11:00 | Mark it down: Sunday, January 3rd, Jayme's hosting Build Your Own Cara |
| 165 | 3.0% | instagram | Dec 28, 11:00 | 2026 is pulling up and Azucar is throwing the door wide open 🎉 |
| 173 | 1.2% | instagram | Dec 20, 11:00 | 🚨 DRAG QUEEN KARAOKE IS BACK, MIJA. Grab the mic, grab a seat, grab a  |
| 202 | 5.0% | instagram | Dec 24, 11:00 | No controller skills required, no judgment allowed — just your communi |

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

