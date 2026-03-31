"""
Example: AI agent monitoring a hashtag's engagement and sentiment.

Usage:
    MAINLAYER_TOKEN=your-token python examples/monitor_hashtag.py
"""

import os
import httpx

BASE_URL = os.environ.get("SOCIAL_API_URL", "http://localhost:8000")
TOKEN = os.environ.get("MAINLAYER_TOKEN", "your-mainlayer-token-here")

HEADERS = {"X-Mainlayer-Token": TOKEN}


def monitor_hashtag(tag: str):
    resp = httpx.get(f"{BASE_URL}/hashtags/{tag}", headers=HEADERS)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return

    resp.raise_for_status()
    data = resp.json()

    print(f"Hashtag: {data['hashtag']}")
    print(f"  Posts (7d): {data['total_posts_7d']:,}")
    print(f"  Unique authors: {data['unique_authors_7d']:,}")
    print(f"  Avg engagement: {data['avg_engagement_rate']}%")
    print(f"  Sentiment: {data['sentiment_score']} ({data['sentiment_label'] if 'sentiment_label' in data else 'n/a'})")
    print(f"  Is trending: {data['is_trending']}")
    print(f"  Top co-hashtags: {', '.join(data['top_co_hashtags'][:3])}")

    print("\n  Volume (last 7 days):")
    for day in data["volume_history_7d"]:
        bar = "█" * (day["volume"] // max(1, max(d["volume"] for d in data["volume_history_7d"]) // 20))
        print(f"    {day['date']}: {bar} {day['volume']:,}")


def get_account_metrics(account: str):
    resp = httpx.get(f"{BASE_URL}/metrics/{account}", headers=HEADERS)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return

    resp.raise_for_status()
    data = resp.json()
    print(f"\nAccount: @{data['account']} ({data['platform']})")
    print(f"  Followers: {data['followers']:,}")
    print(f"  Engagement rate: {data['engagement_rate_pct']}%")
    print(f"  30d growth: {data['growth_rate_30d_pct']}%")
    print(f"  Posts/week: {data['post_frequency_per_week']}")


if __name__ == "__main__":
    monitor_hashtag("AIAgents")
    get_account_metrics("mainlayer_fr")
