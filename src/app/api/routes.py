import asyncio

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.graphs.message_graph import message_graph

router = APIRouter()


def format_sse(data: str, event: str = "message") -> str:
    return f"event: {event}\ndata: {data}\n\n"


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/stream")
async def stream(message: str = "hola") -> StreamingResponse:
    async def event_generator():
        yield format_sse("iniciando stream", "message")
        await asyncio.sleep(0.1)

        graph_result = message_graph.invoke({"message": message})
        yield format_sse(graph_result["response"], "message")
        await asyncio.sleep(0.1)

        yield format_sse("fin", "done")

    return StreamingResponse(event_generator(), media_type="text/event-stream")
