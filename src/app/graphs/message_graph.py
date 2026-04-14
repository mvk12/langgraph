from typing import TypedDict

from langchain_core.runnables import RunnableLambda
from langgraph.graph import END, StateGraph


class MessageState(TypedDict, total=False):
    message: str
    response: str


def _respond(state: MessageState) -> MessageState:
    message = state.get("message", "")
    responder = RunnableLambda(lambda text: f"LangGraph recibió: {text}")
    return {"response": responder.invoke(message)}


def build_message_graph():
    graph = StateGraph(MessageState)
    graph.add_node("respond", _respond)
    graph.set_entry_point("respond")
    graph.add_edge("respond", END)
    return graph.compile()


message_graph = build_message_graph()
