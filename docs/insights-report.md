# Azúcar — real engagement report

_Generated 2026-11-29 13:11 PST by `code/analyze_insights.py`. Numbers come from the Meta Graph API, joined to `posts_queue.json`._

## What this is built on

- **15** published posts with metrics, of 139 marked posted in the queue
- **1922** Instagram posts and **8490** Facebook posts on file
- **72** daily account snapshots

> ⚠️ **Thin data.** Under 20 matched posts, treat every table below as a direction to check, not a conclusion. The daily snapshots need a few weeks to become useful.

## 1. Does posting more cost us reach?

The reason we paused. Every published post, labelled with how many posts went out that same day across all events:

| Posts that day (all events) | Posts measured | Median reach | Median eng. rate |
|---|---:|---:|---:|
| 1-4 posts | 2 | 465 | 3.7% |
| 5-9 posts | 4 | 310 (-33%) | 3.2% |
| 10-19 posts | 9 | 308 (-34%) | 4.5% |

_Read the first row as the baseline: what a post does on a quiet day. If the busy rows sit well below it, the flyers are eating each other. Based on 2 posts in the quietest bucket._

## 2. When are our followers actually online?


| Hour (Pacific) | Followers online (avg) |
|---|---:|
| 19:00 | 1,078 |
| 20:00 | 1,078 |
| 18:00 | 1,072 |
| 17:00 | 1,061 |
| 16:00 | 1,055 |
| 15:00 | 1,048 |
| 14:00 | 1,029 |
| 13:00 | 1,028 |

_Peak: **19:00**. Current slots are 11:00 and 19:00._

## 3. What performs


### Platform

| Platform | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| instagram | 15 | 320 | 4.5% |


### Media type

| Media type | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| FEED | 15 | 320 | 4.5% |


### Time slot

| Time slot | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| morning | 6 | 399 | 4.9% |
| evening | 9 | 301 | 2.9% |


### Day of week

| Day of week | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| Tuesday | 4 | 364 | 3.1% |


### Campaign

| Campaign | Posts | Median reach | Median eng. rate |
|---|---:|---:|---:|
| cadence_cartoon_chaos_drag_show | 4 | 358 | 2.1% |


## 4. Ten best posts we have ever published

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 608 | 4.6% | instagram | Nov 23, 19:00 | Snow outside, sparkle inside ❄️🎄 Picture this: the bass drops, the lig |
| 534 | 4.9% | instagram | Nov 10, 19:00 | Toons don't play nice on this stage 🎬⚡ Cartoon Chaos is crashing into  |
| 525 | 10.1% | instagram | Nov 23, 19:00 | Mark it, mija — la tarjeta ya salió. 🔥 Abelle Fantasy is hosting SEX-E |
| 448 | 12.5% | instagram | Nov 25, 11:00 | Here's everything you need to know so you don't miss it. 🗒️ My Little  |
| 407 | 5.4% | instagram | Nov 24, 11:00 | Save this for Friday 📌 Here's everything you need to know: Reggaeton 2 |
| 402 | 5.2% | instagram | Nov 26, 11:00 | Come matching. Come cute. Come sexy. Come exactly as you are — the Ran |
| 396 | 2.5% | instagram | Nov 19, 11:00 | Save this one — everything you need for Cartoon Chaos at Azucar 📝🎬 Doo |
| 320 | 1.2% | instagram | Nov 17, 19:00 | Come as your favorite character, come as yourself, come however you wa |
| 308 | 4.5% | instagram | Nov 27, 11:00 | Mark it down now 📌 Drag Me to Christmas hits Azucar Saturday, December |
| 301 | 1.7% | instagram | Nov 22, 19:00 | Toons don't play nice on this stage 🎬⚡ Cartoon Chaos is crashing into  |

### And the five worst

| Reach | Eng. rate | Platform | When | Opening line |
|---:|---:|---|---|---|
| 154 | 0.0% | instagram | Nov 28, 11:00 | Here's everything you need to know 📋 Azucar's Lounge is hosting Build  |
| 208 | 2.9% | instagram | Nov 27, 19:00 | Throwback alert 🚨 Reggaeton 2000's Edition is landing at Azucar and yo |
| 241 | 0.8% | instagram | Nov 24, 19:00 | Come as you are, leave with something only you could've made 🫶 Build Y |
| 241 | 1.2% | instagram | Nov 22, 19:00 | Mark it down — this one's about to sell out your whole Sunday evening  |
| 300 | 6.3% | instagram | Nov 28, 19:00 | Saddle up, Pasco — Beah Hazard's birthday is turning into the biggest  |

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

