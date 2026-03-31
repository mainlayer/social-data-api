# social-data-api

Social trends, hashtag analytics, and account metrics sold to AI agents per query via [Mainlayer](https://mainlayer.fr).

## Overview

This API provides real-time social media data: trending topics, hashtag metrics, and account engagement statistics. Each query is billed as a micropayment through Mainlayer.

**Production Demo:** https://social-data-api.example.com
**API Docs:** https://social-data-api.example.com/docs

## Pricing

- `/trends` — $0.01 per query
- `/hashtags/{tag}` — $0.01 per query
- `/metrics/{account}` — $0.01 per query
- `/health` — FREE

## Agent Example: Pay-Per-Query

```python
from mainlayer import MainlayerClient
import httpx

# Initialize client (agent receives a token from Mainlayer)
client = MainlayerClient(api_key="sk_test_...")
token = client.get_access_token("social-data-api")

# Pay for a single query
response = httpx.get(
    "https://social-data-api.example.com/trends?category=technology",
    headers={"X-Mainlayer-Token": token}
)
trends = response.json()
print(f"Found {len(trends['topics'])} trending topics: {trends}")
```

## Endpoints

| Method | Path | Cost | Description |
|--------|------|------|-------------|
| `GET` | `/trends` | $0.01 | Trending topics (filter: `category`, `platform`, `limit`) |
| `GET` | `/hashtags/{tag}` | $0.01 | Hashtag metrics + 7-day volume history |
| `GET` | `/metrics/{account}` | $0.01 | Account stats: followers, engagement, growth, audience |
| `GET` | `/health` | FREE | Health check |

All paid endpoints require `X-Mainlayer-Token` header.

## Install & Run

```bash
pip install mainlayer httpx
pip install -e ".[dev]"  # for local development

# Run server
uvicorn src.main:app --reload

# Run tests
pytest tests/ -v
```

## Environment Variables

```
MAINLAYER_API_KEY        # Your Mainlayer API key (get at mainlayer.fr)
MAINLAYER_RESOURCE_ID    # Resource ID for this API (displayed in dashboard)
```

## Data Policy

All data is **synthetic and computer-generated** for development and research. Not suitable for production trading or analysis.

📚 [Mainlayer Docs](https://docs.mainlayer.fr) | 🔗 [mainlayer.fr](https://mainlayer.fr)
