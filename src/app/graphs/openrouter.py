import logging

from langchain.messages import SystemMessage, HumanMessage
from langchain_openrouter import ChatOpenRouter

logger = logging.getLogger(__name__)

model = ChatOpenRouter(
    model="openai/gpt-oss-20b",
    temperature=0.5,
)

def chat_with_openrouter(message: str) -> str:
    try:
        logger.info("Invocando OpenRouter")

        system_message = SystemMessage(content="You are a helpful assistant.")
        user_message = HumanMessage(content=message)

        response = model.invoke([system_message, user_message])
        logger.debug(f"Respuesta completa de OpenRouter: {response}")

        return response.content
    except Exception:
        logger.exception("Error en chat_with_openrouter")
        raise