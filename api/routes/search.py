from fastapi import APIRouter
from api.schemas import SearchRequest, SearchResponse
from rag.retriever import retrieve_similar_code

router = APIRouter(prefix="/search", tags=["Code Search"])


@router.post("/", response_model=SearchResponse)
async def search_code(body: SearchRequest):
    """Search vector store for similar code snippets."""
    results = retrieve_similar_code(body.query, language=body.language, k=body.top_k)
    return SearchResponse(results=results)
