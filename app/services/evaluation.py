import asyncio
import json
import logging
from app.services.evaluators.modules.salesEvaluator import SalesEvaluator

logger = logging.getLogger(__name__)

# Initialize the SalesEvaluator once so it can be reused across API requests
evaluator = SalesEvaluator()

async def calculate_evaluation_metrics(eval_doc) -> dict:
    """
    Process a conversation and calculate evaluation metrics using the DSPy LLM module.
    """
    eval_doc.status = "processing"
    await eval_doc.save()
    
    # Convert the conversation dict to a nicely formatted string for the LLM
    conversation_text = json.dumps(eval_doc.conversation, indent=2)
    
    try:
        # DSPy calls are currently synchronous network requests.
        # We wrap it in asyncio.to_thread so it doesn't freeze the FastAPI server while waiting for OpenAI.
        prediction = await asyncio.to_thread(evaluator, conversation_text)
        
        if hasattr(prediction, 'rationale'):
            logger.info(f"Chain of Thought Rationale for {eval_doc.conversation_id}:\n{prediction.rationale}")
        
        metrics = {
            "rationale": getattr(prediction, 'rationale', None),
            "overall_score": prediction.overall_score,
            "coherence": prediction.coherence,
            "relevance": prediction.relevance,
            "feedback": prediction.feedback
        }
        eval_doc.status = "completed"
        
    except Exception as e:
        # If the LLM call fails (e.g., invalid API key, timeout), capture the error
        metrics = {"error": str(e)}
        eval_doc.status = "failed"
    
    eval_doc.metrics = metrics
    await eval_doc.save()
    return metrics
