# social-data-api
![CI](https://github.com/mainlayer/social-data-api/actions/workflows/ci.yml/badge.svg)

Social trends, hashtag analytics, and account metrics sold to AI agents per query via Mainlayer.

## Install

```bash
pip install mainlayer httpx
```

## Quickstart

```python
import httpx

response = httpx.get(
    "https://your-api.com/trends",
    headers={"X-Mainlayer-Token": "your-token"}
)
print(response.json())
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/trends` | Trending topics (filter by category, platform) |
| `GET` | `/hashtags/{tag}` | Hashtag metrics and 7-day volume history |
| `GET` | `/metrics/{account}` | Account follower stats and engagement data |
| `GET` | `/health` | Health check |

All endpoints (except `/health`) require `X-Mainlayer-Token` header.

## Running locally

```bash
pip install -e ".[dev]"
uvicorn src.main:app --reload
```

## Running tests

```bash
pytest tests/
```

## Environment variables

| Variable | Description |
|----------|-------------|
| `MAINLAYER_API_KEY` | Your Mainlayer API key |
| `MAINLAYER_RESOURCE_ID` | The resource ID for this API |

📚 [mainlayer.fr](https://mainlayer.fr)
