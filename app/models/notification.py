from pydantic import BaseModel

class Notification(BaseModel):
    to: int
    text: str
