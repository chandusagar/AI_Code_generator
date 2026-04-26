"""
Code Generator Agent
- Uses retrieved code snippets (RAG) + user request
- Calls LLM to generate code
"""
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from graph.state import AgentState
from config.settings import settings

llm = ChatOpenAI(model=settings.llm_model, temperature=0.2)

prompt = ChatPromptTemplate.from_messages([
    ("system", (
        "You are an expert {language} developer. "
        "Generate clean, well-commented code based on the user request. "
        "Use the reference code snippets below if helpful.\n\n"
        "Reference snippets:\n{retrieved_code}"
    )),
    ("human", "{user_request}"),
])

chain = prompt | llm


def code_generator_agent(state: AgentState) -> AgentState:
    snippets = "\n\n".join(state.get("retrieved_code", []))
    result = chain.invoke({
        "language": state["language"],
        "retrieved_code": snippets or "No reference snippets found.",
        "user_request": state["user_request"],
    })
    return {
        **state,
        "generated_code": result.content,
        "status": "generated",
    }
