import logging

from langchain.agents import create_agent
from langchain_core.messages import SystemMessage
from langchain_openrouter import ChatOpenRouter
from langgraph.graph import MessagesState

from app.graphs.system_prompt import system_prompt

logger = logging.getLogger(__name__)

model = ChatOpenRouter(
    model="openai/gpt-oss-20b",
    temperature=0.5,
)

agent = create_agent(model=model, system_prompt=SystemMessage(content=system_prompt), tools=[])

class State(MessagesState):
    user_id: int
    chat_id: int

def node(state: State) -> State:
    last_message = state.get("messages")[-1].content

    response = agent.invoke(
        {"messages": [{"role": "user", "content": last_message}]}
    )

    logger.debug(f"Respuesta del agente: {response}")

    # ai_message = AIMessage(content=response["messages"][-1].content)

    return {
        "messages": response["messages"],
    }

def make_graph():
    from langgraph.graph import StateGraph, END

    graph = StateGraph(State)
    graph.add_node("node", node)
    graph.set_entry_point("node")
    graph.add_edge("node", END)

    return graph.compile()