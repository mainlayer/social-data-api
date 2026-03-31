"""Mainlayer per-query billing for the Social Data API."""

from __future__ import annotations

import os
from fastapi import HTTPException, Header
from mainlayer import MainlayerClient

ml = MainlayerClient(api_key=os.environ.get("MAINLAYER_API_KEY", ""))
RESOURCE_ID = os.environ.get("MAINLAYER_RESOURCE_ID", "")


async def require_payment(x_mainlayer_token: str = Header(...)):
    """Verify Mainlayer payment token; raise HTTP 402 if not authorised."""
    access = await ml.resources.verify_access(RESOURCE_ID, x_mainlayer_token)
    if not access.authorized:
        raise HTTPException(
            status_code=402,
            detail={
                "error": "payment_required",
                "message": "This endpoint is billed per query. Get access at mainlayer.fr",
                "payment_url": "https://mainlayer.fr",
            },
        )
    return access
