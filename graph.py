from langgraph.graph import END, StateGraph

from agents import executor_node, planner_node, researcher_node
from state import SwarmState


def route_after_execution(state: SwarmState) -> str:
    if state["error_log"]:
        return "planner_node"
    return END


workflow = StateGraph(SwarmState)

workflow.add_node("researcher_node", researcher_node)
workflow.add_node("planner_node", planner_node)
workflow.add_node("executor_node", executor_node)

workflow.set_entry_point("researcher_node")
workflow.add_edge("researcher_node", "planner_node")
workflow.add_edge("planner_node", "executor_node")
workflow.add_conditional_edges(
    "executor_node",
    route_after_execution,
    {
        "planner_node": "planner_node",
        END: END,
    },
)

app = workflow.compile()
