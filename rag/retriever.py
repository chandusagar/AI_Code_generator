"""
Retriever
- High-level function used by agents to fetch relevant code snippets
"""
from rag.vector_store import similarity_search


def retrieve_similar_code(query: str, language: str = None, k: int = 4) -> list[str]:
    """Retrieve top-k similar code snippets for a given query."""
    filter_by = {"language": language} if language else None
    return similarity_search(query, k=k, filter=filter_by)
