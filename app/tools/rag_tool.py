from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2"
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

vectorstore = Chroma(
    collection_name="research_rag",
    embedding_function=embedding,
    persist_directory="./data"
)


def add_documents(documents):

    chunks = splitter.split_documents(
        documents
    )

    vectorstore.add_documents(
        chunks
    )


def retrieve(query):

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )

    return retriever.invoke(query)