from app.tools.tavily_tool import search_web
from dotenv import load_dotenv

load_dotenv()



def researcher_agent(plan):

    results = []

    for task in plan:
        docs = search_web(task)

        results.append({
            "task": task,
            "result": docs
        })

    return results