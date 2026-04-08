import streamlit as st

from graph import app as swarm_app


st.title("Zero-Day Patch Swarm")

cve_id = st.text_input("Enter CVE ID", value="CVE-2026-0001")

if st.button("Deploy Swarm"):
    initial_state = {
        "cve_id": cve_id.strip() or "CVE-2026-0001",
        "affected_servers": [],
        "patch_plan": "",
        "current_step": "initialized",
        "error_log": [],
    }

    st.write("### Live Swarm Output")
    for event in swarm_app.stream(initial_state):
        for node_name, state_update in event.items():
            st.write(f"Agent: `{node_name}`")
            st.json(state_update)
