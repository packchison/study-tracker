from pydantic import BaseModel
from typing import Optional
class QuestionResponse(BaseModel):
    id:int
    title:str
    subject:str

class QuestionCreate(BaseModel):
    title:str
    subject:str
    user_id:int

class QuestionUpdate(BaseModel):
    title: Optional[str] = None
    subject: Optional[str] = None