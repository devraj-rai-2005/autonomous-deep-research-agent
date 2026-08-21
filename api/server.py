from fastapi import FastAPI
from pydantic import BaseModel

from app.graph.workflow import build_graph

app = FastAPI()

graph = build_graph()


class ResearchRequest(BaseModel):
    query: str


@app.post("/research")
def research(req: ResearchRequest):

    state = {
        "query": req.query,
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

    return {
        "report": result["final_report"]
    }