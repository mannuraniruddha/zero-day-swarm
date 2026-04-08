import random

from state import SwarmState


def researcher_node(state: SwarmState) -> dict:
    return {
        "affected_servers": ["web-01", "db-02", "api-03"],
        "current_step": "research_done",
    }


def planner_node(state: SwarmState) -> dict:
    has_error = bool(state["error_log"])
    patch_plan = (
        "Revised Plan: Mitigating failure"
        if has_error
        else "Initial Plan: Phased rollout"
    )
    return {
        "patch_plan": patch_plan,
        "error_log": [],
        "current_step": "plan_ready",
    }


def executor_node(state: SwarmState) -> dict:
    if random.random() < 0.5:
        return {
            "error_log": ["SSH Timeout on web-01"],
            "current_step": "execution_failed",
        }
    return {
        "error_log": [],
        "current_step": "execution_success",
    }
