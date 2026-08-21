from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0
)


def planner_agent(query):

    prompt = f"""
    Break the following research topic
    into detailed research tasks.

    Topic:
    {query}
    """

    response = llm.invoke(prompt)

    return response.text.split("\n")