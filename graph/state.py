from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """Shared state passed between all agents in the graph."""
    messages: Annotated[list, add_messages]   # conversation history
    user_request: str                          # original user request
    retrieved_code: List[str]                  # RAG-retrieved code snippets
    generated_code: str                        # code produced by generator agent
    review_feedback: str                       # feedback from reviewer agent
    final_code: str                            # approved final code
    language: str                              # target programming language
    status: str                                # current pipeline status
