import sys
import os

# Add project root to path
ROOT_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(ROOT_DIR)



import streamlit as st

from app.graph.workflow import build_graph

graph = build_graph()

st.title(
    "Autonomous Deep Research Agent"
)

query = st.text_input(
    "Research Topic"
)

if st.button(
    "Start Research"
):

    state = {
        "query": query,
        "plan": [],
        "research_data": [],
        "verified_data": [],
        "reflection": {},
        "final_report": "",
        "memory": {},
        "iteration": 0,
        "confidence": 0,
        "missing_topics": [],
    }

    result = graph.invoke(state)

    st.markdown(
        result["final_report"]
    )