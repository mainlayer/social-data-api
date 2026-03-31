"""Mock social data generator for the Social Data API."""

from __future__ import annotations

import hashlib
import random
from datetime import datetime, timedelta


def _seed(key: str) -> random.Random:
    """Deterministic RNG seeded from a string key."""
    seed = int(hashlib.md5(key.encode()).hexdigest(), 16) % (2**32)
    return random.Random(seed)


PLATFORMS = ["twitter", "instagram", "tiktok", "reddit", "linkedin", "youtube"]
CATEGORIES = ["technology", "sports", "entertainment", "politics", "health", "finance", "science"]

_TRENDING_TOPICS: list[dict] = [
    {"id": "t001", "topic": "AI Agents", "category": "technology", "hashtags": ["#AIAgents", "#ArtificialIntelligence"]},
    {"id": "t002", "topic": "Climate Summit 2025", "category": "politics", "hashtags": ["#ClimateSummit", "#ClimateAction"]},
    {"id": "t003", "topic": "Champions League Final", "category": "sports", "hashtags": ["#UCLFinal", "#ChampionsLeague"]},
    {"id": "t004", "topic": "Quantum Computing Breakthrough", "category": "science", "hashtags": ["#QuantumComputing", "#TechNews"]},
    {"id": "t005", "topic": "Stock Market Rally", "category": "finance", "hashtags": ["#StockMarket", "#Investing"]},
    {"id": "t006", "topic": "New Streaming Series", "category": "entertainment", "hashtags": ["#MustWatch", "#Streaming"]},
    {"id": "t007", "topic": "Fitness Challenge", "category": "health", "hashtags": ["#FitnessChallenge", "#Wellness"]},
    {"id": "t008", "topic": "Open Source AI Models", "category": "technology", "hashtags": ["#OpenSource", "#LLM"]},
    {"id": "t009", "topic": "Space Exploration", "category": "science", "hashtags": ["#SpaceX", "#NASAMars"]},
    {"id": "t010", "topic": "Crypto Regulation", "category": "finance", "hashtags": ["#CryptoRegulation", "#FinTech"]},
]


def get_trending_topics(
    category: str | None = None,
    platform: str | None = None,
    limit: int = 10,
) -> list[dict]:
    rng = _seed(f"trending-{datetime.utcnow().strftime('%Y-%m-%d-%H')}")
    topics = _TRENDING_TOPICS.copy()

    if category:
        topics = [t for t in topics if t["category"] == category.lower()]

    result = []
    for i, topic in enumerate(topics[:limit]):
        r = _seed(topic["id"])
        volume = r.randint(10_000, 5_000_000)
        sentiment = r.uniform(-1.0, 1.0)
        result.append({
            "rank": i + 1,
            "id": topic["id"],
            "topic": topic["topic"],
            "category": topic["category"],
            "hashtags": topic["hashtags"],
            "platform": platform or rng.choice(PLATFORMS),
            "volume_24h": volume,
            "volume_change_pct": round(r.uniform(-50, 200), 1),
            "sentiment_score": round(sentiment, 3),
            "sentiment_label": "positive" if sentiment > 0.2 else ("negative" if sentiment < -0.2 else "neutral"),
            "peak_hour_utc": r.randint(0, 23),
            "top_region": r.choice(["US", "UK", "IN", "BR", "DE", "JP", "FR", "CA", "AU"]),
            "sampled_at": datetime.utcnow().isoformat() + "Z",
        })
    return result


def get_hashtag_data(tag: str) -> dict:
    tag_clean = tag.lstrip("#").lower()
    r = _seed(f"hashtag-{tag_clean}")

    def _volume_series(days: int) -> list[dict]:
        base = r.randint(1000, 500_000)
        series = []
        for d in range(days):
            dt = (datetime.utcnow() - timedelta(days=days - d - 1)).strftime("%Y-%m-%d")
            series.append({"date": dt, "volume": int(base * r.uniform(0.6, 1.4))})
        return series

    return {
        "hashtag": f"#{tag_clean}",
        "total_posts_7d": r.randint(5_000, 10_000_000),
        "unique_authors_7d": r.randint(100, 500_000),
        "avg_engagement_rate": round(r.uniform(0.5, 12.0), 2),
        "top_platforms": random.sample(PLATFORMS, k=3),
        "sentiment_score": round(r.uniform(-1.0, 1.0), 3),
        "top_co_hashtags": [f"#{tag_clean}related{i}" for i in range(1, 6)],
        "volume_history_7d": _volume_series(7),
        "peak_day": (datetime.utcnow() - timedelta(days=r.randint(0, 6))).strftime("%Y-%m-%d"),
        "is_trending": r.random() > 0.4,
        "category": r.choice(CATEGORIES),
        "sampled_at": datetime.utcnow().isoformat() + "Z",
    }


def get_account_metrics(account: str) -> dict:
    r = _seed(f"account-{account.lower()}")
    followers = r.randint(100, 10_000_000)
    return {
        "account": account,
        "platform": r.choice(PLATFORMS),
        "followers": followers,
        "following": r.randint(10, min(followers, 5000)),
        "posts_total": r.randint(10, 50_000),
        "avg_likes_per_post": round(r.uniform(10, followers * 0.1), 1),
        "avg_comments_per_post": round(r.uniform(1, followers * 0.01), 1),
        "avg_shares_per_post": round(r.uniform(0, followers * 0.005), 1),
        "engagement_rate_pct": round(r.uniform(0.1, 15.0), 2),
        "post_frequency_per_week": round(r.uniform(0.5, 21.0), 1),
        "audience_top_countries": random.sample(["US", "UK", "IN", "BR", "DE", "JP", "FR", "CA"], k=3),
        "audience_age_18_24_pct": round(r.uniform(10, 50), 1),
        "audience_age_25_34_pct": round(r.uniform(20, 45), 1),
        "growth_rate_30d_pct": round(r.uniform(-5, 30), 2),
        "verified": r.random() > 0.7,
        "sampled_at": datetime.utcnow().isoformat() + "Z",
    }
