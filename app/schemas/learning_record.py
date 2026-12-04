from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LearningRecordCreate(BaseModel):
    question_id:int
    result:bool
    duration:int

class LearningRecordResponse(BaseModel):
    id:int
    question_id:int
    studied_at:datetime
    result:bool
    duration:int

class LearningRecordUpdate(BaseModel):
    result:Optional[bool]=None
    duration:Optional[int]=None

class LearningStats(BaseModel):
    total_records:int
    correct_count:int
    incorrect_count:int
    accuracy_rate:float
    total_duration:int
    average_duration:float