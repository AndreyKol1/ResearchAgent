from langchain_core.messages import HumanMessage

from .memory import initialize_memory, get_conversation_memory
from utils.tracing import tracing_setup
from utils.logs import get_logger
from .graph import create_graph

logger = get_logger()

langfuse, langfuse_handler = tracing_setup()
logger.info("Successfully initialized tracing modules")

checkpointer = initialize_memory()
logger.info("Successfully initialized memory for an agent")

agent = create_graph().compile(checkpointer=checkpointer)
logger.info("Successfully built graph with memory for an agent")

def chat_with_agent(user_input: str, thread_id: str = "default_conversation") -> str:
    """Chat with the model"""
    message = [HumanMessage(content=user_input)]
    config = {
        "configurable": {"thread_id": thread_id},
        "callbacks": [langfuse_handler]
    }
    
    response = agent.invoke({"messages": message}, config=config)

    logger.info("Received response from an agent")
    return response["messages"][-1].content

