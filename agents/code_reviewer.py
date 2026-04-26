"""
Code Reviewer Agent
- Reviews generated code for correctness, style, and best practices
- Returns "fix: ..." feedback if issues found, or "approved" if clean
"""
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from graph.state import AgentState
from config.settings import settings

llm = ChatOpenAI(model=settings.llm_model, temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", (
        "You are a senior code reviewer. Review the {language} code below. "
        "If it needs fixes, respond with 'fix: <brief reason>'. "
        "If it looks good, respond with 'approved'."
    )),
    ("human", "Code to review:\n```{language}\n{generated_code}\n```"),
])

chain = prompt | llm


def code_reviewer_agent(state: AgentState) -> AgentState:
    result = chain.invoke({
        "language": state["language"],
        "generated_code": state["generated_code"],
    })
    feedback = result.content.strip()
    final = state["generated_code"] if "approved" in feedback.lower() else ""

    return {
        **state,
        "review_feedback": feedback,
        "final_code": final,
        "status": "reviewed",
    }
