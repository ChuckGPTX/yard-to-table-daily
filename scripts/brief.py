#!/usr/bin/env python3
"""Generate a daily briefing for Telegram delivery — summarizes top gardening signals."""
from datetime import datetime
from scripts.utils.db import get_db, init_db


def get_top_signals(limit: int = 5):
    conn = get_db()
    rows = conn.execute(
        """SELECT * FROM signals
           WHERE status = 'new'
           ORDER BY score DESC, created_at DESC LIMIT ?""",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


def format_briefing(signals) -> str:
    date_str = datetime.now().strftime("%A, %B %d, %Y")
    lines = [
        "🌱 **Yard to Table Daily Briefing**",
        f"📅 {date_str}",
        "",
    ]
    if not signals:
        lines.append("No new signals today. Quiet day in the garden.")
        return "\n".join(lines)

    lines.append(f"🔍 Top {len(signals)} gardening signals:\n")
    for i, s in enumerate(signals, 1):
        lines.append(f"**{i}. {s['title']}**")
        if s["category"]:
            lines.append(f"   📂 {s['category'].replace('_', ' ').title()}")
        if s["score"] is not None:
            lines.append(f"   ⭐ Score: {s['score']}/5")
        if s["summary"]:
            lines.append(f"   📝 {s['summary'][:150]}")
        if s["url"]:
            lines.append(f"   🔗 {s['url']}")
        lines.append("")

    lines.append("📝 Run `python3 -m scripts.draft` to generate today's newsletter draft.")
    return "\n".join(lines)


def generate_daily_briefing():
    init_db()
    signals = get_top_signals(limit=5)
    return format_briefing(signals)


if __name__ == "__main__":
    print(generate_daily_briefing())
