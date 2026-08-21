def supervisor_agent(state):

    confidence = state["confidence"]

    if confidence < 0.7:
        return "research"

    return "report"