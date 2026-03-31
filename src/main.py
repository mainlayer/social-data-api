"""
Social Data API

Sell trending topics, social metrics, and hashtag data to AI agents.
Per-query pricing via Mainlayer.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from fastapi import FastAPI, Depends, Query

from .billing import require_payment
from .data import get_trending_topics, get_hashtag_data, get_account_metrics, CATEGORIES, PLATFORMS

app = FastAPI(
    title="Social Data API",
    description="Social trends, hashtag analytics, and account metrics sold per query via Mainlayer.",
    version="1.0.0",
)


@app.get("/trends")
async def get_trends(
    category: Optional[str] = Query(None, description=f"Filter by category: {', '.join(CATEGORIES)}"),
    platform: Optional[str] = Query(None, description=f"Filter by platform: {', '.join(PLATFORMS)}"),
    limit: int = Query(10, ge=1, le=50),
    _access=Depends(require_payment),
):
    """
    Get currently trending topics across social platforms.
    Results are updated hourly. Billed per call.
    """
    topics = get_trending_topics(category=category, platform=platform, limit=limit)
    return {
        "topics": topics,
        "total": len(topics),
        "sampled_at": datetime.utcnow().isoformat() + "Z",
        "note": "Data is synthetic — for AI research and development use only.",
    }


@app.get("/hashtags/{tag}")
async def get_hashtag(
    tag: str,
    _access=Depends(require_payment),
):
    """
    Get engagement metrics and 7-day volume history for a hashtag.
    Pass the tag with or without the leading #.
    """
    data = get_hashtag_data(tag)
    return data


@app.get("/metrics/{account}")
async def get_metrics(
    account: str,
    _access=Depends(require_payment),
):
    """
    Get social metrics for a public account handle.
    Returns follower count, engagement rates, audience demographics, and growth data.
    """
    data = get_account_metrics(account)
    return data


@app.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}
