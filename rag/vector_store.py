"""
Vector Store (ChromaDB)
- Stores and retrieves embedded code chunks
"""
import chromadb
from langchain_chroma import Chroma
from rag.embedder import embeddings
from config.settings import settings

COLLECTION_NAME = "code_snippets"

# Persistent ChromaDB client
_client = chromadb.PersistentClient(path=settings.chroma_db_path)


def get_vector_store() -> Chroma:
    """Return a Chroma vector store backed by the persistent client."""
    return Chroma(
        client=_client,
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
    )


def add_documents(texts: list[str], metadatas: list[dict] = None):
    """Add code chunks to the vector store."""
    store = get_vector_store()
    store.add_texts(texts=texts, metadatas=metadatas or [{} for _ in texts])


def similarity_search(query: str, k: int = 4, filter: dict = None) -> list[str]:
    """Search vector store and return top-k matching code chunks."""
    store = get_vector_store()
    docs = store.similarity_search(query, k=k, filter=filter)
    return [doc.page_content for doc in docs]
