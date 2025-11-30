import os
from typing import List, Dict, Any

import requests
from requests import HTTPError


class OllamaClient:
    def __init__(self, base_url: str | None = None):
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    def list_models(self) -> List[Dict[str, Any]]:
        url = f"{self.base_url.rstrip('/')}/api/tags"
        response = requests.get(url, timeout=10)
        try:
            response.raise_for_status()
        except HTTPError as exc:  # pragma: no cover - passthrough for clarity
            raise RuntimeError(f"Failed to query Ollama: {exc}") from exc

        payload = response.json() or {}
        return payload.get("models", [])
