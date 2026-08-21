MAX_ITERATIONS = 3


def supervisor_router(state):

    confidence = state["confidence"]

    iteration = state["iteration"]

    if (
        confidence < 0.7
        and iteration < MAX_ITERATIONS
    ):
        return "research"

    return "report"