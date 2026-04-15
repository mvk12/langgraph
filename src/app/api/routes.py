import asyncio
import logging
from datetime import datetime, timezone

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from langchain_core.messages import HumanMessage as HM

from app.graphs.example import make_graph
from app.graphs.message_graph import message_graph

router = APIRouter()
logger = logging.getLogger(__name__)


def format_sse(data: str, event: str = "message") -> str:
    timestamp = datetime.now(timezone.utc).isoformat()
    return f"time: {timestamp}\nevent: {event}\ndata: {data}\n\n"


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

@router.get("/stream2")
async def stream2(message: str = "hola, como te llamas?") -> StreamingResponse:
    human_message = HM(content=message)

    graph = make_graph()

    def event_generator():
        yield format_sse("iniciando stream", "message")

        for chunk in graph.stream({"messages": [human_message], "stream_mode": "messages"}):
            messages = chunk["node"]["messages"]
            logger.debug(f"Chunk recibido: {str(messages)}")
            for msg in messages:
                logger.debug(f"Mensaje en chunk: {msg.content}")
                yield format_sse((str(msg.content)), "message")

        yield format_sse("fin", "done")

    return StreamingResponse(event_generator(), media_type="text/event-stream")

