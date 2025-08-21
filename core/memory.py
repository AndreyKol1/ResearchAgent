
from langgraph.checkpoint.memory import InMemorySaver

def initialize_memory() -> InMemorySaver:
    checkpointer = InMemorySaver()
    return checkpointer

def get_conversation_memory(agent: str, thread_id: str = "default_conversation"):
    """Return a full conversation history for a given thread_id"""
    try:
        current_state = agent.get_state(config={"configurable": {"thread_id": thread_id}})
        return current_state.values.get("messages", [])
    except Exception as e:
        print(f"No conversation history found for thread {thread_id}: {e}")
        return []