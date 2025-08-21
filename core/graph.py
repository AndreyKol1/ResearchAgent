from typing import TypedDict, Annotated, List

from langchain_core.messages import HumanMessage, AIMessage

from langgraph.graph import START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition


from tools.tools import get_arxiv_document, summarize_paper
from utils.model import initialize_llm

llm = initialize_llm()
tools = [get_arxiv_document, summarize_paper]
llm_with_tools = llm.bind_tools(tools)

class AgentState(TypedDict):
    messages: Annotated[list[AIMessage | HumanMessage], add_messages]

def assistant(state: AgentState):
    return{
        "messages": [llm_with_tools.invoke(state["messages"])]
    }

def create_graph() -> StateGraph:
    builder = StateGraph(AgentState)

    builder.add_node("assistant", assistant)
    builder.add_node("tools", ToolNode(tools))

    builder.add_edge(START, "assistant")
    builder.add_conditional_edges(
        "assistant",
        tools_condition,
    )

    builder.add_edge("tools", "assistant")
    return builder