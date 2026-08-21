from langgraph.graph import StateGraph
from langgraph.graph import END

from app.graph.state import ResearchState

from app.graph.nodes import (
    planner_node,
    researcher_node,
    fact_checker_node,
    reflector_node,
    report_node,
    memory_node,
)

from app.graph.edges import supervisor_router


def build_graph():

    graph = StateGraph(
        ResearchState
    )

    graph.add_node(
        "planner",
        planner_node
    )

    graph.add_node(
        "research",
        researcher_node
    )

    graph.add_node(
        "fact_check",
        fact_checker_node
    )

    graph.add_node(
        "reflect",
        reflector_node
    )

    graph.add_node(
        "report",
        report_node
    )

    graph.add_node(
        "memory",
        memory_node
    )

    graph.set_entry_point(
        "planner"
    )

    graph.add_edge(
        "planner",
        "research"
    )

    graph.add_edge(
        "research",
        "fact_check"
    )

    graph.add_edge(
        "fact_check",
        "reflect"
    )

    graph.add_conditional_edges(
        "reflect",
        supervisor_router,
        {
            "research": "research",
            "report": "report",
        },
    )

    graph.add_edge(
        "report",
        "memory"
    )

    graph.add_edge(
        "memory",
        END
    )

    return graph.compile()