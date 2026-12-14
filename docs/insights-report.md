# Azúcar — real engagement report

_Generated 2026-12-13 20:22 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **17** published posts with metrics, of 109 marked posted in the queue
- **1956** Instagram posts and **8551** Facebook posts on file
- **84** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 3 | 434 | 3.7% |
| 5-9 posts | 3 | 252 (-42%) | 2.8% |
| 10-19 posts | 11 | 254 (-41%) | 1.6% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 3 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,081 |
| 20:00 | 1,081 |
| 18:00 | 1,074 |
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
| instagram | 17 | 254 | 1.8% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 17 | 254 | 1.8% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 6 | 286 | 2.7% |
| evening | 9 | 254 | 1.8% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 3 | 639 | 1.6% |
| Tuesday | 3 | 352 | 2.2% |
| Thursday | 3 | 248 | 0.8% |


### Campaign

_Not enough data yet._


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 658 | 9.4% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 639 | 1.6% | instagram | Dec 07, 19:00 | Feel that? That's anticipation. 🪢✨ |
| 634 | 2.2% | instagram | Dec 08, 11:00 | A moon-blue Whoville sky, red ornaments glowing, snow falling outside  |
| 434 | 3.7% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |
| 383 | 2.9% | instagram | Dec 12, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 352 | 3.7% | instagram | Dec 08, 11:00 | Mark it down — the ugliest sweaters in Pasco are about to hit Azucar a |
| 329 | 1.5% | instagram | Dec 08, 13:56 | 🔴 SAVE THE DATE: EL 19 TODO SE PINTA DE ROJO 🔴 Vida Amore Divas Show c |
| 321 | 6.9% | instagram | Dec 09, 11:00 | Save the date, write it on your cards ✍️ — Sex-Ed Lotería con las Rein |
| 254 | 1.6% | instagram | Dec 09, 19:00 | The bass is warm, the lights are glowing red and green, and somebody's |
| 252 | 2.8% | instagram | Dec 11, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 112 | 0.0% | instagram | Dec 13, 11:00 | Doesn't matter if you can actually sing or if you're just here for the |
| 162 | 0.0% | instagram | Dec 10, 19:00 | Here's the rundown so you can plan your jueves right 📋🌿 Christmas Plan |
| 169 | 1.8% | instagram | Dec 05, 19:00 | Close your eyes and picture it — twinkle lights, bingo daubers clickin |
| 217 | 0.9% | instagram | Dec 07, 11:00 | You don't need a green thumb to belong at this one 🌵💚 Christmas Plant  |
| 229 | 1.7% | instagram | Dec 11, 19:00 | Picture the room: string lights buzzing red and green, somebody's gran |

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

