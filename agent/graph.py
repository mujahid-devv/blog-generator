from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from agent.nodes.critique import critique_node
from agent.nodes.orchestrator import orchestrator_node
from agent.nodes.reader import reader_node
from agent.nodes.search import search_node
from agent.nodes.writer import writer_node
from agent.state import AgentState


def should_continue(state: AgentState) -> str:
    if state.get("approved", False):
        return "end"

    if state["revision_count"] >= state["max_revisions"]:
        return "end"

    return "writer"


def build_graph() -> CompiledStateGraph:
    graph = StateGraph(AgentState)

    graph.add_node("orchestrator", orchestrator_node)
    graph.add_node("search", search_node)
    graph.add_node("reader", reader_node)
    graph.add_node("writer", writer_node)
    graph.add_node("critique", critique_node)

    graph.add_edge(START, "orchestrator")
    graph.add_edge("orchestrator", "search")
    graph.add_edge("search", "reader")
    graph.add_edge("reader", "writer")
    graph.add_edge("writer", "critique")
    graph.add_conditional_edges(
        "critique",
        should_continue,
        {
            "writer": "writer",
            "end": END,
        },
    )

    return graph.compile()
