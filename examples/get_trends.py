"""
Example: AI agent fetching trending social topics.

Usage:
    MAINLAYER_TOKEN=your-token python examples/get_trends.py
"""

import os
import httpx

BASE_URL = os.environ.get("SOCIAL_API_URL", "http://localhost:8000")
TOKEN = os.environ.get("MAINLAYER_TOKEN", "your-mainlayer-token-here")

HEADERS = {"X-Mainlayer-Token": TOKEN}


def get_trends(category: str | None = None, limit: int = 5):
    params = {"limit": limit}
    if category:
        params["category"] = category

    resp = httpx.get(f"{BASE_URL}/trends", headers=HEADERS, params=params)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return

    resp.raise_for_status()
    data = resp.json()
    print(f"Top {len(data['topics'])} trending topics:\n")
    for t in data["topics"]:
        sentiment = t["sentiment_label"]
        volume = t["volume_24h"]
        print(f"  #{t['rank']} {t['topic']} ({t['category']}) — {volume:,} mentions — {sentiment}")


if __name__ == "__main__":
    print("=== All categories ===")
    get_trends(limit=5)
    print("\n=== Technology only ===")
    get_trends(category="technology", limit=3)
