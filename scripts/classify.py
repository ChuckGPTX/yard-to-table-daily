#!/usr/bin/env python3
"""Classify signals into Yard to Table categories using keyword matching."""
from scripts.utils.db import get_db

KEYWORDS = {
    "today_task": ["water", "prune", "transplant", "fertilize", "mulch", "pest", "harvest", "plant", "sow", "seed", "weed"],
    "plant_focus": ["tomato", "pepper", "lettuce", "carrot", "bean", "squash", "potato", "herb", "kale", "spinach", "radish", "cucumber", "onion", "garlic", "strawberry", "blueberry"],
    "mistake_fix": ["yellow leaves", "leggy", "damping off", "blossom drop", "overwater", "underwater", "yellow", "wilt", "rot", "blight", "mold", "fungus", "pest", "aphid", "bug"],
    "experiment": ["bucket", "container", "shade", "regrow", "scrap", "diy", "trellis", "kids", "fun", "experiment", "project", "sprout", "hydroponic", "vertical"],
    "pest_alert": ["aphid", "caterpillar", "beetle", "blight", "disease", "outbreak", "warning", "infestation", "mildew", "rust", "wilt"],
    "weather_tip": ["frost", "heat", "drought", "rain", "temperature", "cold", "hot", "weather", "climate", "watering", "mulch"],
    "seasonal": ["spring", "summer", "fall", "autumn", "winter", "season", "calendar", "planting time", "harvest time", "zone", "frost date"],
}


def classify_signal(title: str, summary: str) -> str:
    text = (title + " " + summary).lower()
    scores = {cat: sum(1 for kw in keywords if kw in text) for cat, keywords in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "uncategorized"


def classify_all_new():
    conn = get_db()
    rows = conn.execute("SELECT id, title, summary FROM signals WHERE status = 'new' AND category IS NULL").fetchall()
    for row in rows:
        category = classify_signal(row["title"], row["summary"] or "")
        conn.execute("UPDATE signals SET category = ? WHERE id = ?", (category, row["id"]))
    conn.commit()
    conn.close()
    print(f"Classified {len(rows)} signals")


if __name__ == "__main__":
    classify_all_new()
