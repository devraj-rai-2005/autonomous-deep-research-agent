import sys
import os

# Add project root to path
ROOT_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(ROOT_DIR)




from app.graph.workflow import build_graph


def main():

    graph = build_graph()

    query = input("\nEnter Research Topic: ")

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

    final_report = ""

    print("\n")

    for event in graph.stream(state):

        step = list(event.keys())[0]

        print(f"STEP: {step}")

        # Save report when report node executes
        if step == "report":
            final_report = event["report"].get(
                "final_report",
                ""
            )

    print("\n")
    print("=" * 80)
    print("FINAL REPORT")
    print("=" * 80)
    print()

    if final_report:
        print(final_report)
    else:
        print("No report generated.")


if __name__ == "__main__":
    main()