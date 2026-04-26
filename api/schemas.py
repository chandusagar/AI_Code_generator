from pydantic import BaseModel
from typing import Optional


class GenerateRequest(BaseModel):
    request: str
    language: Optional[str] = "python"


class GenerateResponse(BaseModel):
    final_code: str
    review_feedback: str
    status: str
    language: str


class SearchRequest(BaseModel):
    query: str
    language: Optional[str] = None
    top_k: Optional[int] = 4


class SearchResponse(BaseModel):
    results: list[str]
