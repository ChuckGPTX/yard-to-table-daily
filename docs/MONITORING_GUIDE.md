# Yard to Table Daily — Monitoring Guide

## Sources Monitored

### RSS Feeds
| Source | Type | URL |
|---|---|---|
| Cornell Cooperative Extension | University extension | https://ccecolumbia.cce.cornell.edu/feed.xml |
| University of Minnesota Extension | University extension | https://extension.umn.edu/yard-and-garden/rss.xml |
| Penn State Extension | University extension | https://extension.psu.edu/programs/master-gardener/rss.xml |
| Almanac.com | Gardening blog | https://www.almanac.com/rss/gardening |
| Epic Gardening Blog | Gardening blog | https://www.epicgardening.com/feed/ |
| MI Gardener Blog | Gardening blog | https://migardener.com/blogs/news.atom |
| Johnny's Selected Seeds | Seed company | https://www.johnnyseeds.com/feed.xml |
| Gardening Know How | Gardening blog | https://www.gardeningknowhow.com/feed/ |
| Horticulture Magazine | Gardening blog | https://www.horticulturemagazine.com/feed/ |
| Reddit r/gardening | Community | https://www.reddit.com/r/gardening/.rss |
| Reddit r/vegetablegardening | Community | https://www.reddit.com/r/vegetablegardening/.rss |
| Reddit r/homestead | Community | https://www.reddit.com/r/homestead/.rss |

### YouTube Channels
- Epic Gardening
- MI Gardener
- Self Sufficient Me
- Huw Richards
- Jessica Sowards

## Signal Categories

| Category | Description |
|---|---|
| `today_task` | Watering, pruning, transplanting, fertilizing, mulching, pest check, harvesting |
| `plant_focus` | Plant highlights, growing guides |
| `mistake_fix` | Common problems and solutions |
| `experiment` | Kid-friendly or budget experiments |
| `pest_alert` | Pest warnings and disease outbreaks |
| `weather_tip` | Weather-related growing advice |
| `seasonal` | Seasonal planting calendars and timing |

## Scoring Criteria (0-5)

| Criterion | Points | Keywords |
|---|---|---|
| Actionable | 0-2 | how to, step, guide, tips, when to, best, simple, easy, beginner |
| Home growing relevance | 0-2 | grow, plant, harvest, food, vegetable, fruit, garden, container, small space |
| Budget-friendly | 0-1 | cheap, budget, free, diy, recycle, bucket, low cost |
| Seasonal urgency | 0-1 | now, this week, this month, season, spring, summer, fall, today |

## Pipeline Commands

```bash
# Step 1: Scan RSS feeds
python3 -m scripts.monitor

# Step 2: Classify signals
python3 -m scripts.classify

# Step 3: Score signals
python3 -m scripts.score

# Step 4: Generate daily briefing (for Telegram)
python3 -m scripts.brief

# Step 5: Generate full daily newsletter draft
python3 -m scripts.draft
```

## Cron Automation

### Daily Briefing (Telegram)
- **Schedule:** 6:00 AM daily
- **Action:** Run monitor → classify → score → brief → deliver to Telegram

### Daily Newsletter Draft
- **Schedule:** 7:00 AM daily
- **Action:** Run draft → enhance with house style → deliver to Telegram for review
