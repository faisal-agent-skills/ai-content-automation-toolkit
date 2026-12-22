"""Minimal OpenAI-compatible chat client using only the standard library."""

from __future__ import annotations

import json
import os
import urllib.request


def generate(prompt: str) -> str:
    """Send a prompt to an OpenAI-compatible API and return the reply text."""
    api_key = os.environ["AI_API_KEY"]
    base_url = os.environ.get("AI_BASE_URL", "https://api.openai.com/v1")
    model = os.environ.get("AI_MODEL", "gpt-4o-mini")

    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You write clear, honest business content. "
                    "Never invent prices, specs, discounts or guarantees.",
                },
                {"role": "user", "content": prompt},
            ],
        }
    ).encode("utf-8")

    request = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"].strip()
