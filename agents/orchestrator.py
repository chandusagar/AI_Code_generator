"""
Orchestrator Agent
- Receives the raw user request
- Decides the target language and enriches the state
- Triggers RAG retrieval before generation
"""
from graph.state import AgentState
from rag.retriever import retrieve_similar_code


def orchestrator_agent(state: AgentState) -> AgentState:
    request = state["user_request"]

    # Detect language from request (simple heuristic — extend as needed)
    language = "python"
    for lang in ["javascript", "typescript", "sql", "java", "go"]:
        if lang in request.lower():
            language = lang
            break

    # Retrieve similar code from vector store for context
    retrieved = retrieve_similar_code(request, language=language)

    return {
        **state,
        "language": language,
        "retrieved_code": retrieved,
        "status": "orchestrated",
    }
