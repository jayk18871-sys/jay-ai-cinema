"""Replicate text-to-video integration.

Wraps the Replicate REST API to start a video prediction and poll its status.
Requires REPLICATE_API_TOKEN. The model can be overridden with
REPLICATE_VIDEO_MODEL (default: minimax/video-01).
"""

import os

import httpx

REPLICATE_API_BASE = "https://api.replicate.com/v1"
DEFAULT_VIDEO_MODEL = "minimax/video-01"


def _token():
    token = os.getenv("REPLICATE_API_TOKEN")
    if not token:
        raise RuntimeError("REPLICATE_API_TOKEN is not set")
    return token


def _model():
    return os.getenv("REPLICATE_VIDEO_MODEL", DEFAULT_VIDEO_MODEL)


def create_prediction(prompt: str) -> dict:
    """Start a text-to-video prediction on Replicate and return it."""
    headers = {
        "Authorization": f"Bearer {_token()}",
        "Content-Type": "application/json",
        "Prefer": "wait=0",
    }
    body = {"input": {"prompt": prompt}}

    owner, name = _model().split("/", 1)
    url = f"{REPLICATE_API_BASE}/models/{owner}/{name}/predictions"

    r = httpx.post(url, headers=headers, json=body, timeout=60)
    r.raise_for_status()
    return r.json()


def get_prediction(prediction_id: str) -> dict:
    """Fetch the current state of a prediction from Replicate."""
    headers = {"Authorization": f"Bearer {_token()}"}
    url = f"{REPLICATE_API_BASE}/predictions/{prediction_id}"

    r = httpx.get(url, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()
