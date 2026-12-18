
from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from rag.ingestion import DB_DIRECTORY, EMBEDDING_MODEL


@lru_cache(maxsize=1)
def get_retriever():
    """Load the embedding model and ChromaDB only once."""

    print("Initializing RAG system...")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    vector_db = Chroma(
        collection_name="personal_assistant",
        embedding_function=embeddings,
        persist_directory=str(DB_DIRECTORY)
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    print("RAG system initialized successfully!")

    return retriever


def search_knowledge(query: str) -> str:
    """Search the knowledge base for relevant information."""

    try:
        retriever = get_retriever()
        documents = retriever.invoke(query)

        if not documents:
            return "No relevant information found in the knowledge base."

        results = []

        for document in documents:
            results.append(document.page_content)

        return "\n\n".join(results)

    except Exception as error:
        return f"Knowledge search error: {error}"


if __name__ == "__main__":
    question = "What tools can the personal assistant use?"

    print("Question:", question)
    print("\nSearch results:")
    print(search_knowledge(question))

    print("\nTesting second search...")
    print(search_knowledge("What are the privacy rules?"))
