import dspy
from app.core.config import settings

def init_dspy():
    """
    Initialize global AI provider settings for DSPy.
    This runs once at application startup.
    """
    # In DSPy 2.5+, dspy.OpenAI was replaced by the unified dspy.LM interface.
    # We prefix the model with 'openai/' so it knows which API to call.
    model_name = f"openai/{settings.OPENAI_MODEL}" if not settings.OPENAI_MODEL.startswith("openai/") else settings.OPENAI_MODEL
    
    lm = dspy.LM(model=model_name, api_key=settings.OPENAI_API_KEY, max_tokens=1000)
    dspy.settings.configure(lm=lm)
