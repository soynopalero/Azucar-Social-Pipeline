# Azúcar — real engagement report

_Generated 2026-12-12 21:05 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **22** published posts with metrics, of 149 marked posted in the queue
- **1953** Instagram posts and **8548** Facebook posts on file
- **83** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 4 | 354 | 2.9% |
| 5-9 posts | 5 | 211 (-40%) | 1.5% |
| 10-19 posts | 13 | 228 (-36%) | 1.6% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 4 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,081 |
| 20:00 | 1,081 |
| 18:00 | 1,075 |
| 17:00 | 1,066 |
| 16:00 | 1,059 |
| 15:00 | 1,051 |
| 14:00 | 1,033 |
| 13:00 | 1,031 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 22 | 231 | 1.6% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 22 | 231 | 1.6% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 7 | 232 | 2.2% |
| evening | 13 | 218 | 1.6% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 3 | 630 | 1.6% |
| Tuesday | 5 | 316 | 1.6% |
| Thursday | 4 | 228 | 1.5% |
| Sunday | 3 | 218 | 0.6% |
| Saturday | 3 | 166 | 1.8% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_build_your_own_carabiner_night | 5 | 232 | 0.7% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 657 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 630 | 1.6% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 623 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 433 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 341 | 3.5% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 316 | 1.6% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 303 | 7.3% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 302 | 1.3% | instagram | Dec 01, 19:00 | Mark it down 🚨 Build Your Own Carabiner Night is coming to Azucar and  |
| 276 | 0.7% | instagram | Nov 24, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |
| 238 | 1.7% | instagram | Dec 09, 19:00 | The bass is warm, the lights are glowing red and green, and somebody's |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 30 | 13.3% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 142 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 166 | 1.8% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 181 | 0.6% | instagram | Dec 06, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |
| 195 | 1.5% | instagram | Dec 11, 19:00 | Picture the room: string lights buzzing red and green, somebody's gran |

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

