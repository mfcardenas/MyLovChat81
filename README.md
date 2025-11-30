# MyLovChat81

Backend service powered by FastAPI that integrates with Ollama and supports configurable chat profiles stored in a lightweight database.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Start the API (default SQLite database `./app.db` and Ollama at `http://localhost:11434`):

   ```bash
   uvicorn app.main:app --reload
   ```

   Optional environment variables:

   - `DATABASE_URL`: set to a PostgreSQL/SQLite URL.
   - `OLLAMA_BASE_URL`: Ollama server URL (defaults to `http://localhost:11434`).

## Endpoints

- `GET /models`: proxies Ollama `/api/tags` and returns available models.
- `POST /profiles`: create a profile (`name`, `model`, optional `system_prompt`, optional `parameters`).
- `GET /profiles`: list profiles.
- `GET /profiles/{id}`: retrieve a profile.
- `PUT /profiles/{id}`: update a profile.
- `DELETE /profiles/{id}`: delete a profile.

## Profile middleware

Requests may include the header `X-Profile-ID` to load a stored profile. When present and valid, the resolved profile dictionary is exposed at `request.state.profile` for downstream route handlers.
