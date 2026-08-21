from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent
from app.agents.fact_checker import fact_checker_agent
from app.agents.reflector import reflector_agent
from app.agents.report_writer import report_writer_agent

from app.memory.store import save_memory
from app.tools.report_saver import save_report


def planner_node(state):

    plan = planner_agent(
        state["query"]
    )

    return {
        "plan": plan,
        "iteration": 0,
    }


def researcher_node(state):

    research = researcher_agent(
        state["plan"]
    )

    return {
        "research_data": research
    }


def fact_checker_node(state):

    verified = fact_checker_agent(
        state["research_data"]
    )

    return {
        "verified_data": verified
    }


def reflector_node(state):

    reflection = reflector_agent(
        state["verified_data"]
    )

    return {
        "reflection": reflection,
        "confidence": reflection.confidence_score,
        "missing_topics": reflection.missing_topics,
        "iteration": state["iteration"] + 1,
    }


def report_node(state):

    report = report_writer_agent(
        state["verified_data"]
    )

    save_report(report)

    return {
        "final_report": report
    }


def memory_node(state):

    save_memory(
        state["final_report"]
    )

    return {
        "memory": {
            "saved": True
        }
    } 