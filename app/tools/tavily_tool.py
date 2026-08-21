import os
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

search_tool = TavilySearch(
    max_results=5
)


def search_web(query: str):
    results = search_tool.invoke(query)
    return results