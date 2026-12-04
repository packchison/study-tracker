from app.schemas.learning_record import LearningRecordCreate,LearningRecordResponse,LearningRecordUpdate,LearningStats
from app.api.deps import get_db
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.question import Question
from app.models.learning_record import LearningRecord
from datetime import datetime

router=APIRouter(
    prefix="/learning_records",
    tags=["learning-records"]
)

@router.post("/",response_model=LearningRecordResponse,status_code=201)
def post_learning_records(data:LearningRecordCreate,db:Session=Depends(get_db)):
    question=db.get(Question,data.question_id)
    if question is None:
        raise HTTPException(status_code=404,detail="Not Found")
    result=LearningRecord(**data.model_dump())
    result.question=question
    result.studied_at=datetime.now()
    db.add(result)
    db.commit()
    db.refresh(result)
    return result

@router.get("/",response_model=list[LearningRecordResponse],status_code=200)
def get_learning_records(user_id:int,db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(status_code=404,detail="Not Found")
    query=db.query(LearningRecord).join(Question).filter(
        Question.user_id==user_id
    ).all()
    return query

@router.get("/stats/",response_model=LearningStats,status_code=200)
def get_stats(user_id:int,db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(status_code=404,detail="Not Found")
    query=db.query(LearningRecord).join(Question).filter(
        Question.user_id==user_id
    )
    total_records=query.with_entities(func.count(LearningRecord.id)).scalar()
    if total_records == 0:
        return LearningStats(
            total_records=0,
            correct_count=0,
            incorrect_count=0,
            accuracy_rate=0.0,
            total_duration=0,
            average_duration=0.0,
        )
    correct_count=query.filter(
                        LearningRecord.result==True
                        ).with_entities(
                        func.count(LearningRecord.id)
                        ).scalar()
    incorrect_count=query.filter(LearningRecord.result==False).with_entities(
        func.count(LearningRecord.id)
    ).scalar()
    accuracy_rate=round((correct_count/total_records)*100,2)
    total_duration=query.with_entities(func.sum(LearningRecord.duration)).scalar()
    average_duration=round(total_duration/total_records,2)
    return LearningStats(
            total_records=total_records,
            correct_count=correct_count,
            incorrect_count=incorrect_count,
            accuracy_rate=accuracy_rate,
            total_duration=total_duration,
            average_duration=average_duration,
        )

@router.get("/{record_id}",response_model=LearningRecordResponse,status_code=200)
def get_learning_record(user_id:int,record_id:int,db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(status_code=404,detail="Not Found")
    query=db.query(LearningRecord).join(Question).filter(
        Question.user_id==user_id,
        LearningRecord.id==record_id
    ).first()
    if query is None:
        raise HTTPException(status_code=404,detail="Not Found")
    return query

    
@router.patch("/{record_id}",response_model=LearningRecordResponse,status_code=200)
def patch_learning_record(record_id:int,user_id:int,data:LearningRecordUpdate,db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(status_code=404,detail="Not Found")
    query=db.query(LearningRecord).join(Question).filter(
        Question.user_id==user_id,
        LearningRecord.id==record_id
    ).first()
    if query is None:
        raise HTTPException(status_code=404,detail="Not Found")
    if data.result is not None:
        query.result=data.result
    if data.duration is not None:
        query.duration=data.duration
    db.commit()
    db.refresh(query)
    return query

@router.delete("/{record_id}",status_code=204)
def delete_learning_record(record_id:int,user_id:int,db:Session=Depends(get_db)):
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(status_code=404,detail="Not Found")
    query=db.query(LearningRecord).join(Question).filter(
        Question.user_id==user_id,
        LearningRecord.id==record_id
    ).first()
    if query is None:
         raise HTTPException(status_code=404,detail="Not Found")
    db.delete(query)
    db.commit()
