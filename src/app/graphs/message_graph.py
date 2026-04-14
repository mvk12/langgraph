from typing import TypedDict

from langgraph.graph import END, StateGraph
from app.graphs.openrouter import chat_with_openrouter


class MessageState(TypedDict, total=False):
    message: str
    response: str


def _respond(state: MessageState) -> MessageState:
    message = state.get("message", "")

    response = chat_with_openrouter(message)
    return {"response": response}


def build_message_graph():
    graph = StateGraph(MessageState)
    graph.add_node("respond", _respond)
    graph.set_entry_point("respond")
    graph.add_edge("respond", END)
    return graph.compile()


message_graph = build_message_graph()
