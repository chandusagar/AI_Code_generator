from langgraph.graph import StateGraph, END
from graph.state import AgentState
from agents.orchestrator import orchestrator_agent
from agents.code_generator import code_generator_agent
from agents.code_reviewer import code_reviewer_agent
from agents.code_debugger import code_debugger_agent


def build_workflow() -> StateGraph:
    """
    Multi-Agent Workflow:

    user_request
        │
        ▼
    orchestrator  ──►  code_generator  ──►  code_reviewer
                                                  │
                              ◄────── needs fix ──┘
                              │
                        code_debugger
                              │
                              ▼
                           END (final_code)
    """
    graph = StateGraph(AgentState)

    # Register agent nodes
    graph.add_node("orchestrator", orchestrator_agent)
    graph.add_node("code_generator", code_generator_agent)
    graph.add_node("code_reviewer", code_reviewer_agent)
    graph.add_node("code_debugger", code_debugger_agent)

    # Define edges
    graph.set_entry_point("orchestrator")
    graph.add_edge("orchestrator", "code_generator")
    graph.add_edge("code_generator", "code_reviewer")

    # Conditional: reviewer passes or sends to debugger
    graph.add_conditional_edges(
        "code_reviewer",
        lambda state: "code_debugger" if "fix" in state.get("review_feedback", "").lower() else END,
    )
    graph.add_edge("code_debugger", END)

    return graph.compile()


# Compiled app — import this in main.py or API routes
app = build_workflow()
