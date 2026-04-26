from fastapi import APIRouter
from api.schemas import GenerateRequest, GenerateResponse
from graph.workflow import app

router = APIRouter(prefix="/generate", tags=["Code Generation"])


@router.post("/", response_model=GenerateResponse)
async def generate_code(body: GenerateRequest):
    """Run the multi-agent pipeline to generate code."""
    initial_state = {
        "messages": [],
        "user_request": body.request,
        "language": body.language,
        "retrieved_code": [],
        "generated_code": "",
        "review_feedback": "",
        "final_code": "",
        "status": "pending",
    }
    result = app.invoke(initial_state)
    return GenerateResponse(
        final_code=result["final_code"] or result["generated_code"],
        review_feedback=result["review_feedback"],
        status=result["status"],
        language=result["language"],
    )
