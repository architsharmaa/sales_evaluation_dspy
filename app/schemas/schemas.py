from pydantic import BaseModel
from typing import Optional

from typing import Dict, Any, Union, List

class EvaluationUpload(BaseModel):
    user: str
    conversation_id: str
    conversation: Union[Dict[str, Any], List[Dict[str, Any]]]

class EvaluationQuery(BaseModel):
    user: str
    conversation_id: str

class EvaluationResponse(BaseModel):
    user: str
    conversation_id: str
    conversation: Union[Dict[str, Any], List[Dict[str, Any]]]
    metrics: Optional[Dict[str, Any]] = None
    status: str
    
    class Config:
        from_attributes = True
