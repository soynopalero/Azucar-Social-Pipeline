# Azúcar — real engagement report

_Generated 2026-12-03 07:39 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **18** published posts with metrics, of 121 marked posted in the queue
- **1930** Instagram posts and **8507** Facebook posts on file
- **75** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 5-9 posts | 7 | 446 | 4.5% |
| 10-19 posts | 11 | 263 (-41%) | 2.5% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 7 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,079 |
| 20:00 | 1,078 |
| 18:00 | 1,073 |
| 17:00 | 1,062 |
| 16:00 | 1,056 |
| 15:00 | 1,048 |
| 14:00 | 1,030 |
| 13:00 | 1,029 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 18 | 367 | 4.0% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 18 | 367 | 4.0% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 8 | 400 | 4.9% |
| evening | 10 | 308 | 3.0% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 4 | 518 | 6.1% |
| Tuesday | 4 | 265 | 2.4% |
| Wednesday | 3 | 136 | 2.5% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_drag_me_to_christmas | 4 | 314 | 3.5% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 992 | 3.5% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 636 | 9.1% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 617 | 4.5% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 479 | 12.1% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 446 | 5.4% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 436 | 5.0% | instagram | Nov 24, 11:00 | Save this for Friday 📌 Here's everything you need to know: Reggaeton 2 |
| 419 | 7.6% | instagram | Nov 30, 11:00 | Glitter in the air, bass in your chest, and cake frosting flying somew |
| 406 | 6.4% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |
| 381 | 4.7% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 353 | 4.5% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 122 | 2.5% | instagram | Dec 02, 19:00 | Mic check, villancico style 🎤🎄 Alejandro's grabbing the mic first and  |
| 136 | 2.2% | instagram | Dec 02, 11:00 | Blonde, bold, and ready to run the show 💥 Lylac is stepping into the h |
| 201 | 0.5% | instagram | Nov 28, 11:00 | Here's everything you need to know 📋 Azucar's Lounge is hosting Build  |
| 222 | 1.8% | instagram | Dec 01, 19:00 | Mark it down 🚨 Build Your Own Carabiner Night is coming to Azucar and  |
| 247 | 2.4% | instagram | Nov 30, 19:00 | She's bringing Big Grrrl energy straight to Pasco 🔥🎄 Jayla Rose, speci |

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

