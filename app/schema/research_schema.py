from pydantic import BaseModel, Field
from typing import List


class ResearchPlan(BaseModel):
    tasks: List[str]


class FactVerification(BaseModel):
    claim: str
    verdict: str
    explanation: str


class ReflectionOutput(BaseModel):

    continue_research: bool = Field(
        description="Should more research be performed"
    )

    confidence_score: float

    missing_topics: List[str]

    suggested_queries: List[str]


class FinalReport(BaseModel):

    title: str

    executive_summary: str

    findings: str

    conclusion: str

    references: List[str]