"""
Embedder
- Wraps LangChain OpenAI embeddings for use across the RAG pipeline
"""
from langchain_openai import OpenAIEmbeddings
from config.settings import settings

embeddings = OpenAIEmbeddings(model=settings.embedding_model)
