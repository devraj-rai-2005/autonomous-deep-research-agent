from typing import TypedDict, List, Dict, Any


class ResearchState(TypedDict):

    query: str

    plan: List[str]

    research_data: List[Dict[str, Any]]

    verified_data: List[Dict[str, Any]]

    reflection: Dict[str, Any]

    final_report: str

    memory: Dict[str, Any]

    iteration: int

    confidence: float

    missing_topics: List[str]