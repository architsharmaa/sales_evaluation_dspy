from beanie import Document
from pydantic import Field
from typing import Optional, Union

class ConversationEvaluation(Document):
    user: str
    conversation_id: str
    conversation: Union[dict, list]
    metrics: Optional[dict] = None
    status: str = "pending"

    class Settings:
        name = "evaluations"
