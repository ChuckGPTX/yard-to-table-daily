#!/usr/bin/env python3
"""Monitor RSS feeds and store new items as signals in the database."""
import feedparser
import re
from datetime import datetime
from scripts.utils.db import get_db, init_db
from scripts.utils.sources import RSS_FEEDS


def strip_html(text: str) -> str:
    """Remove HTML tags and clean up whitespace."""
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def fetch_feed(url: str, source_name: str) -> list[dict]:
    feed = feedparser.parse(url)
    items = []
    for entry in feed.entries[:5]:
        summary = ""
        if hasattr(entry, "summary"):
            summary = strip_html(entry.summary[:500])
        elif hasattr(entry, "description"):
            summary = strip_html(entry.description[:500])
        items.append({
            "title": strip_html(entry.get("title", "")),
            "url": entry.get("link", ""),
            "summary": summary,
            "source": source_name,
            "fetched_at": datetime.utcnow().isoformat(),
        })
    return items


def store_signals(items: list[dict]):
    conn = get_db()
    count = 0
    for item in items:
        cur = conn.execute(
            """INSERT OR IGNORE INTO signals (title, url, source, source_type, summary, status, fetched_at)
               VALUES (?, ?, ?, 'rss', ?, 'new', ?)""",
            (item["title"], item["url"], item["source"], item["summary"], item["fetched_at"]),
        )
        count += cur.rowcount
    conn.commit()
    conn.close()
    return count


def scan_all_feeds():
    init_db()
    total_new = 0
    for name, url in RSS_FEEDS.items():
        print(f"  Scanning: {name}")
        try:
            items = fetch_feed(url, name)
            added = store_signals(items)
            total_new += added
            print(f"    Found {len(items)} items, {added} new")
        except Exception as e:
            print(f"    Error: {e}")
    print(f"\nTotal new signals: {total_new}")
    return total_new


if __name__ == "__main__":
    print("Scanning gardening RSS feeds...\n")
    scan_all_feeds()
