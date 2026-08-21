from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2"
)

memory_db = Chroma(
    collection_name="research_memory",
    embedding_function=embedding,
    persist_directory="./memory_db"
)


def save_memory(report):

    doc = Document(
        page_content=report,
        metadata={
            "type": "research_report"
        }
    )

    memory_db.add_documents([doc])


def retrieve_memory(query):

    retriever = memory_db.as_retriever(
        search_kwargs={"k": 5}
    )

    return retriever.invoke(query)