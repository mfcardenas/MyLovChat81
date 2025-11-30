from fastapi import APIRouter, HTTPException

from ..ollama import OllamaClient

router = APIRouter(prefix="/models", tags=["models"])


def _client() -> OllamaClient:
    return OllamaClient()


@router.get("", summary="List available Ollama models")
async def list_models():
    client = _client()
    try:
        models = client.list_models()
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {"models": models}
