from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0
)


def report_writer_agent(data):

    prompt = f"""
    Create a professional
    research report.

    {data}
    """

    response = llm.invoke(prompt)

    return response.text