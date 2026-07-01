"""Source definitions for Yard to Table Daily monitoring."""

# RSS feeds — gardening blogs, extension offices, seed companies
RSS_FEEDS = {
    # University extension services
    "Cornell Cooperative Extension": "https://ccecolumbia.cce.cornell.edu/feed.xml",
    "University of Minnesota Extension Yard & Garden": "https://extension.umn.edu/yard-and-garden/rss.xml",
    "Penn State Extension": "https://extension.psu.edu/programs/master-gardener/rss.xml",
    # Gardening blogs
    "Almanac.com": "https://www.almanac.com/rss/gardening",
    "Epic Gardening Blog": "https://www.epicgardening.com/feed/",
    "MI Gardener Blog": "https://migardener.com/blogs/news.atom",
    "Johnny's Selected Seeds": "https://www.johnnyseeds.com/feed.xml",
    # General gardening
    "Gardening Know How": "https://www.gardeningknowhow.com/feed/",
    "Horticulture Magazine": "https://www.horticulturemagazine.com/feed/",
    # Reddit
    "Reddit r/gardening": "https://www.reddit.com/r/gardening/.rss",
    "Reddit r/vegetablegardening": "https://www.reddit.com/r/vegetablegardening/.rss",
    "Reddit r/homestead": "https://www.reddit.com/r/homestead/.rss",
}

# YouTube channels — growers and educators
YOUTUBE_CHANNELS = [
    {"name": "Epic Gardening", "channel_id": "UCZiJ6_MgUNBT8FSt_g5SDCw"},
    {"name": "MI Gardener", "channel_id": "UCYcKJqB7nQqQ6qQXhZ9YUqQ"},
    {"name": "Self Sufficient Me", "channel_id": "UCpXq7Bl4mo3Z_PgKgP6VXZw"},
    {"name": "Huw Richards", "channel_id": "UCpXq7Bl4mo3Z_PgKgP6VXZw"},
    {"name": "Jessica Sowards", "channel_id": "UCpXq7Bl4mo3Z_PgKgP6VXZw"},
]

# Signal categories for Yard to Table
SIGNAL_CATEGORIES = [
    "today_task",      # Watering, pruning, transplanting, fertilizing, mulching, pest check, harvesting
    "plant_focus",     # Plant highlights, growing guides
    "mistake_fix",     # Common problems and solutions
    "experiment",      # Kid-friendly or budget experiments
    "pest_alert",      # Pest warnings and disease outbreaks
    "weather_tip",     # Weather-related growing advice
    "seasonal",        # Seasonal planting calendars and timing
]


def get_all_sources():
    return {
        "rss": RSS_FEEDS,
        "youtube": YOUTUBE_CHANNELS,
        "categories": SIGNAL_CATEGORIES,
    }
