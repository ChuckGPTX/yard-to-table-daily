#!/usr/bin/env python3
"""Generate the daily Yard to Table Daily newsletter with 4 articles."""
from datetime import datetime
from pathlib import Path
from scripts.utils.db import get_db, init_db

DRAFT_DIR = Path(__file__).parent.parent / "content" / "articles" / "drafts"


def get_top_signal_by_category(category: str, limit: int = 1):
    conn = get_db()
    rows = conn.execute(
        """SELECT * FROM signals
           WHERE status = 'new' AND category = ?
           ORDER BY score DESC, created_at DESC LIMIT ?""",
        (category, limit),
    ).fetchall()
    conn.close()
    return rows


def get_general_top_signals(limit: int = 5):
    conn = get_db()
    rows = conn.execute(
        """SELECT * FROM signals
           WHERE status = 'new'
           ORDER BY score DESC, created_at DESC LIMIT ?""",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


def generate_daily_issue():
    init_db()
    date_str = datetime.now().strftime("%Y-%m-%d")
    day_name = datetime.now().strftime("%A, %B %d")

    # Gather best signals per category
    task_signal = get_top_signal_by_category("today_task", 1)
    plant_signal = get_top_signal_by_category("plant_focus", 1)
    mistake_signal = get_top_signal_by_category("mistake_fix", 1)
    experiment_signal = get_top_signal_by_category("experiment", 1)
    general_signals = get_general_top_signals(8)

    lines = [
        f"# Yard to Table Daily — {day_name}",
        "",
        "> Practical gardening for regular people. Grow real food at home.",
        "",
        "---",
        "",
    ]

    # Article 1: Today's Grow Task
    lines.append("## 🌱 Today's Grow Task")
    lines.append("")
    if task_signal:
        s = task_signal[0]
        lines.append(f"**{s['title']}**")
        lines.append("")
        if s["summary"]:
            lines.append(f"{s['summary'][:300]}")
            lines.append("")
        lines.append("**Your task today:** Take 10 minutes and do this one thing. That's it.")
        lines.append("")
        if s["url"]:
            lines.append(f"[Read more]({s['url']})")
            lines.append("")
    else:
        lines.append("*No specific task signal today — default to: Check your soil moisture. Stick your finger 2 inches deep. If dry, water deeply. If damp, wait a day.*")
        lines.append("")
    lines.append("---")
    lines.append("")

    # Article 2: Plant of the Day
    lines.append("## 🌿 Plant of the Day")
    lines.append("")
    if plant_signal:
        s = plant_signal[0]
        lines.append(f"**{s['title']}**")
        lines.append("")
        if s["summary"]:
            lines.append(f"{s['summary'][:400]}")
            lines.append("")
        lines.append("**Quick grow guide:**")
        lines.append("- **Sun needs:** Full sun (6+ hours) unless noted")
        lines.append("- **Container size:** 3-5 gallon minimum for most edibles")
        lines.append("- **Water:** Keep soil consistently moist, not soggy")
        lines.append("- **Harvest:** Check seed packet for days to maturity")
        lines.append("")
        if s["url"]:
            lines.append(f"[Learn more]({s['url']})")
            lines.append("")
    else:
        lines.append("*Today's pick: Cherry tomatoes. They grow in containers, produce all summer, and kids love them. Plant in a 5-gallon bucket with drainage holes, full sun, water daily in hot weather.*")
        lines.append("")
    lines.append("---")
    lines.append("")

    # Article 3: Beginner Mistake Fix
    lines.append("## ⚠️ Beginner Mistake Fix")
    lines.append("")
    if mistake_signal:
        s = mistake_signal[0]
        lines.append(f"**{s['title']}**")
        lines.append("")
        if s["summary"]:
            lines.append(f"{s['summary'][:400]}")
            lines.append("")
        lines.append("**The fix:** Identify the problem early, adjust your watering or spacing, and don't panic — most plants recover.")
        lines.append("")
        if s["url"]:
            lines.append(f"[Read more]({s['url']})")
            lines.append("")
    else:
        lines.append("*Today's fix: Yellow leaves on the bottom of your tomato plant? That's normal — it's just the plant shedding lower leaves as it grows. Only worry if the top leaves yellow or curl.*")
        lines.append("")
    lines.append("---")
    lines.append("")

    # Article 4: Backyard Experiment
    lines.append("## 🔬 Backyard Experiment")
    lines.append("")
    if experiment_signal:
        s = experiment_signal[0]
        lines.append(f"**{s['title']}**")
        lines.append("")
        if s["summary"]:
            lines.append(f"{s['summary'][:400]}")
            lines.append("")
        lines.append("**Try this:** Pick one experiment to test this week. Keep it simple, involve the kids, and see what happens.")
        lines.append("")
        if s["url"]:
            lines.append(f"[Full instructions]({s['url']})")
            lines.append("")
    else:
        lines.append("*Today's experiment: Grow a sweet potato in a glass of water. Stick toothpicks in the middle, suspend it in a jar of water, put it in a sunny window. In 2 weeks you'll see vines growing. Kids love this one.*")
        lines.append("")
    lines.append("---")
    lines.append("")

    # Footer
    lines.append("## 📋 Today's Quick Checklist")
    lines.append("")
    lines.append("- [ ] Check soil moisture (finger test)")
    lines.append("- [ ] Water anything that's dry")
    lines.append("- [ ] Look for pests under leaves")
    lines.append("- [ ] Pick anything that's ripe")
    lines.append("- [ ] Try one experiment")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*Yard to Table Daily — Grow real food at home, one day at a time.*")
    lines.append(f"*Issue: {date_str}*")

    content = "\n".join(lines)

    # Save draft
    DRAFT_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{date_str}-daily.md"
    path = DRAFT_DIR / filename
    path.write_text(content)

    # Save to database
    conn = get_db()
    word_count = len(content.split())
    conn.execute(
        """INSERT INTO articles (title, article_type, content, status, word_count)
           VALUES (?, 'daily', ?, 'draft', ?)""",
        (f"Yard to Table Daily — {day_name}", content, word_count),
    )
    # Mark signals as used
    for s in (task_signal + plant_signal + mistake_signal + experiment_signal):
        conn.execute("UPDATE signals SET status = 'used' WHERE id = ?", (s["id"],))
    conn.commit()
    conn.close()

    return content, path


if __name__ == "__main__":
    content, path = generate_daily_issue()
    print(f"Draft saved: {path}")
    print(f"Word count: {len(content.split())}")
