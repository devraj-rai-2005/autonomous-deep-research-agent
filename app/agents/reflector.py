from langchain_google_genai import ChatGoogleGenerativeAI
from app.schema.research_schema import ReflectionOutput
from dotenv import load_dotenv


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0,
)

structured_llm = llm.with_structured_output(
    ReflectionOutput
)


def reflector_agent(data):

    prompt = f"""
    Analyze this research.

    Determine:

    1. Is more research needed?
    2. Confidence score.
    3. Missing topics.
    4. Suggested searches.

    Research:
    {data}
    """

    return structured_llm.invoke(prompt)