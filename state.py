from typing import List, TypedDict


class SwarmState(TypedDict):
    cve_id: str
    affected_servers: List[str]
    patch_plan: str
    current_step: str
    error_log: List[str]
