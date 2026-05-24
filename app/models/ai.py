from pydantic import BaseModel
from typing import Optional

class AISignal(BaseModel):
    action: str
    confidence: float
    reason: Optional[str]
