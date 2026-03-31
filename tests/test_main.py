"""Tests for the Social Data API."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def mock_mainlayer():
    access_granted = MagicMock(authorized=True)
    access_denied = MagicMock(authorized=False)

    mock_ml = MagicMock()
    mock_ml.resources.verify_access = AsyncMock(return_value=access_granted)

    with patch("src.billing.ml", mock_ml):
        yield mock_ml, access_granted, access_denied


@pytest.fixture()
def client(mock_mainlayer):
    from src.main import app
    return TestClient(app)


def test_get_trends_with_valid_token(client):
    resp = client.get("/trends", headers={"X-Mainlayer-Token": "valid-token"})
    assert resp.status_code == 200
    data = resp.json()
    assert "topics" in data
    assert data["total"] > 0
    assert len(data["topics"]) <= 10


def test_get_trends_filter_by_category(client):
    resp = client.get(
        "/trends",
        headers={"X-Mainlayer-Token": "valid-token"},
        params={"category": "technology"},
    )
    assert resp.status_code == 200
    for topic in resp.json()["topics"]:
        assert topic["category"] == "technology"


def test_get_trends_without_token_returns_422(client):
    resp = client.get("/trends")
    assert resp.status_code == 422


def test_get_trends_with_invalid_token_returns_402(client, mock_mainlayer):
    mock_ml, _, access_denied = mock_mainlayer
    mock_ml.resources.verify_access = AsyncMock(return_value=access_denied)

    resp = client.get("/trends", headers={"X-Mainlayer-Token": "bad-token"})
    assert resp.status_code == 402
    assert resp.json()["detail"]["error"] == "payment_required"


def test_get_hashtag(client):
    resp = client.get("/hashtags/AIAgents", headers={"X-Mainlayer-Token": "valid-token"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["hashtag"] == "#aiagents"
    assert "total_posts_7d" in data
    assert "volume_history_7d" in data
    assert len(data["volume_history_7d"]) == 7


def test_get_metrics(client):
    resp = client.get("/metrics/mainlayer_fr", headers={"X-Mainlayer-Token": "valid-token"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["account"] == "mainlayer_fr"
    assert "followers" in data
    assert "engagement_rate_pct" in data


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"
