from graph import app


def main() -> None:
    initial_state = {
        "cve_id": "CVE-2026-0001",
        "affected_servers": [],
        "patch_plan": "",
        "current_step": "initialized",
        "error_log": [],
    }

    print("Starting LangGraph cybersecurity swarm...\n")
    for event in app.stream(initial_state):
        for agent_name, state_update in event.items():
            current_step = state_update.get("current_step", "unknown")
            error_log = state_update.get("error_log", [])

            print(f"Agent: {agent_name}")
            print(f"Current Step: {current_step}")
            if error_log:
                print(f"Errors: {error_log}")
            else:
                print("Errors: None")
            print("-" * 40)


if __name__ == "__main__":
    main()
