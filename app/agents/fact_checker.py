from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0
)


def fact_checker_agent(research):

    verified = []

    for item in research:

        prompt = f"""
        Verify the factual accuracy
        of this information:

        {item}
        """

        response = llm.invoke(prompt)

        verified.append({
            "research": item,
            "verification": response.content
        })

    return verified