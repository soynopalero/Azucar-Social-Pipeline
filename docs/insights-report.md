# Azúcar — real engagement report

_Generated 2026-12-04 13:25 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **20** published posts with metrics, of 134 marked posted in the queue
- **1932** Instagram posts and **8512** Facebook posts on file
- **76** daily account snapshots

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 5-9 posts | 9 | 424 | 4.1% |
| 10-19 posts | 11 | 273 (-36%) | 2.4% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 9 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,080 |
| 20:00 | 1,079 |
| 18:00 | 1,074 |
| 17:00 | 1,063 |
| 16:00 | 1,057 |
| 15:00 | 1,049 |
| 14:00 | 1,031 |
| 13:00 | 1,029 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 20 | 354 | 3.7% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 20 | 354 | 3.7% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 9 | 396 | 5.0% |
| evening | 11 | 273 | 3.5% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Monday | 4 | 544 | 6.4% |
| Tuesday | 4 | 292 | 2.2% |
| Thursday | 3 | 199 | 4.0% |
| Wednesday | 3 | 177 | 2.3% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_my_little_drag_show | 4 | 446 | 7.2% |
| cadence_drag_me_to_christmas | 4 | 334 | 3.4% |
| cadence_build_your_own_carabiner_night | 4 | 227 | 1.2% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 1,006 | 3.5% | instagram | Nov 29, 19:00 | Mark it down — Friday, December 4th, 9PM, Ranchero Room. Speed Friendi |
| 643 | 9.2% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 619 | 4.5% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 486 | 12.1% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 468 | 8.3% | instagram | Nov 30, 11:00 | Glitter in the air, bass in your chest, and cake frosting flying somew |
| 455 | 5.3% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 444 | 5.0% | instagram | Nov 24, 11:00 | Save this for Friday 📌 Here's everything you need to know: Reggaeton 2 |
| 424 | 6.1% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |
| 396 | 5.1% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 389 | 4.1% | instagram | Nov 29, 19:00 | Every Brick in Whoville is invited 🟢🎄 Doesn't matter where you're from |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 119 | 1.7% | instagram | Dec 03, 11:00 | Picture it 🎄 Soft holiday lights, a table full of beads and little sil |
| 165 | 1.8% | instagram | Dec 02, 11:00 | Blonde, bold, and ready to run the show 💥 Lylac is stepping into the h |
| 177 | 2.3% | instagram | Dec 02, 19:00 | Mic check, villancico style 🎤🎄 Alejandro's grabbing the mic first and  |
| 199 | 4.0% | instagram | Dec 03, 19:00 | Come exactly as you are — rainbow manes, glitter boots, birthday crown |
| 209 | 0.5% | instagram | Nov 28, 11:00 | Here's everything you need to know 📋 Azucar's Lounge is hosting Build  |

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

