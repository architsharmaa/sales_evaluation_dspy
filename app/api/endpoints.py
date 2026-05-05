from fastapi import APIRouter, HTTPException, status, Header, BackgroundTasks

from app.models.models import ConversationEvaluation
from app.schemas.schemas import EvaluationUpload, EvaluationQuery, EvaluationResponse
from app.services.evaluation import calculate_evaluation_metrics

router = APIRouter()

@router.post("/evaluate/upload", response_model=EvaluationResponse, status_code=status.HTTP_200_OK)
async def upload_conversation(
    payload: EvaluationUpload,
    background_tasks: BackgroundTasks,
    x_eval_mode: str = Header(default="sync", description="Set to 'async' for background processing")
):
    # Check if a record already exists
    eval_doc = await ConversationEvaluation.find_one(
        ConversationEvaluation.user == payload.user,
        ConversationEvaluation.conversation_id == payload.conversation_id
    )
    
    if not eval_doc:
        eval_doc = ConversationEvaluation(
            user=payload.user,
            conversation_id=payload.conversation_id,
            conversation=payload.conversation,
            status="pending"
        )
        await eval_doc.insert()
    else:
        eval_doc.conversation = payload.conversation
        eval_doc.status = "pending"
        eval_doc.metrics = None
        await eval_doc.save()

    if x_eval_mode.lower() == "async":
        background_tasks.add_task(calculate_evaluation_metrics, eval_doc)
        return eval_doc
    else:
        await calculate_evaluation_metrics(eval_doc)
        return eval_doc

@router.post("/evaluate/results", response_model=EvaluationResponse)
async def get_evaluation_results(query: EvaluationQuery):
    eval_doc = await ConversationEvaluation.find_one(
        ConversationEvaluation.user == query.user,
        ConversationEvaluation.conversation_id == query.conversation_id
    )
    if not eval_doc:
        raise HTTPException(status_code=404, detail="Evaluation not found")
    return eval_doc


