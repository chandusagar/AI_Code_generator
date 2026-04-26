"""
Code Debugger Agent
- Receives reviewer feedback + generated code
- Fixes the code based on the feedback
"""
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from graph.state import AgentState
from config.settings import settings

llm = ChatOpenAI(model=settings.llm_model, temperature=0.1)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {language} debugger. Fix the code based on the review feedback."),
    ("human", (
        "Original code:\n```{language}\n{generated_code}\n```\n\n"
        "Review feedback: {review_feedback}\n\n"
        "Provide the corrected code only."
    )),
])

chain = prompt | llm


def code_debugger_agent(state: AgentState) -> AgentState:
    result = chain.invoke({
        "language": state["language"],
        "generated_code": state["generated_code"],
        "review_feedback": state["review_feedback"],
    })
    return {
        **state,
        "final_code": result.content,
        "status": "debugged",
    }
