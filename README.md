# Langraph FastAPI

Minimal FastAPI app with SSE, LangChain, and LangGraph.

## Run

```bash
uv sync
uv run uvicorn app.main:app --reload --app-dir src
```

## Endpoints

- `GET /health`
- `GET /api/v1/stream?message=hola`
