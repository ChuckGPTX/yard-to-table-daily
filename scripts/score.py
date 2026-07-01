#!/usr/bin/env python3
"""Score signals on usefulness, relevance, and actionability for home gardeners."""
from scripts.utils.db import get_db

ACTIONABLE_TERMS = ["how to", "step", "guide", "tips", "when to", "best", "simple", "easy", "beginner", "start"]
IMPACT_TERMS = ["grow", "plant", "harvest", "food", "vegetable", "fruit", "garden", "container", "small space"]
BUDGET_TERMS = ["cheap", "budget", "free", "diy", "recycle", "bucket", "container", "save money", "low cost"]
SEASONAL_TERMS = ["now", "this week", "this month", "season", "spring", "summer", "fall", "today"]


def score_signal(title: str, summary: str) -> int:
    text = (title + " " + summary).lower()
    score = 0
    # Actionable (0-2)
    score += min(2, sum(1 for t in ACTIONABLE_TERMS if t in text))
    # Relevance to home growing (0-2)
    score += min(2, sum(1 for t in IMPACT_TERMS if t in text))
    # Budget-friendly bonus (0-1)
    score += 1 if any(t in text for t in BUDGET_TERMS) else 0
    # Seasonal urgency (0-1)
    score += 1 if any(t in text for t in SEASONAL_TERMS) else 0
    return min(score, 5)


def score_all_new():
    conn = get_db()
    rows = conn.execute("SELECT id, title, summary FROM signals WHERE status = 'new'").fetchall()
    for row in rows:
        s = score_signal(row["title"], row["summary"] or "")
        conn.execute("UPDATE signals SET score = ? WHERE id = ?", (s, row["id"]))
    conn.commit()
    conn.close()
    print(f"Scored {len(rows)} signals")


if __name__ == "__main__":
    score_all_new()
