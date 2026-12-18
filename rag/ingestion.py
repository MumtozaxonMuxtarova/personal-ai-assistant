
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge_base" / "assistant_guide.txt"
DB_DIRECTORY = BASE_DIR / ".chroma"

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def create_vector_database():
    """Load documents, create embeddings and save them in ChromaDB."""

    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge base file not found: {KNOWLEDGE_FILE}"
        )

    # 1. Read the knowledge-base document
    text = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    if not text.strip():
        raise ValueError("Knowledge base document is empty.")

    document = Document(
        page_content=text,
        metadata={"source": KNOWLEDGE_FILE.name}
    )

    # 2. Split the document into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents([document])

    # 3. Convert text into embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    # 4. Save vectors in ChromaDB
    vector_db = Chroma(
        collection_name="personal_assistant",
        embedding_function=embeddings,
        persist_directory=str(DB_DIRECTORY)
    )

    ids = [f"assistant-guide-{i}" for i in range(len(chunks))]
    vector_db.add_documents(chunks, ids=ids)

    print("RAG ingestion completed successfully!")
    print(f"Document: {KNOWLEDGE_FILE.name}")
    print(f"Chunks created: {len(chunks)}")
    print(f"Database location: {DB_DIRECTORY}")

    return vector_db


if __name__ == "__main__":
    create_vector_database()
