from fastapi import APIRouter,HTTPException,Depends
from app.schemas.question import QuestionResponse,QuestionCreate,QuestionUpdate
from app.api.deps import get_db
from sqlalchemy.orm import Session
from app.models.question import Question
from app.models.user import User
from app.api.deps import get_current_user


router = APIRouter(
    prefix="/questions",
    tags=["questions"],
)

@router.get("/",response_model=list[QuestionResponse])
def get_questions(current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    return current_user.questions

@router.post("/",response_model=QuestionResponse,status_code=201)
def post_questions(data:QuestionCreate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    question=Question(**data.model_dump(exclude={"user_id"}))
    question.user=current_user
    db.add(question)
    db.commit()
    db.refresh(question)
    return question

@router.get("/{question_id}",response_model=QuestionResponse)
def get_question(question_id:int,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    question=db.get(Question,question_id)
    if question is None or question.user_id!=current_user.id:
        raise HTTPException(status_code=404,detail="Not Found")
    return question


@router.delete("/{question_id}",status_code=204)
def delete_question(question_id:int,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    question=db.get(Question,question_id)
    if question is None or question.user_id != current_user.id:
        raise HTTPException(status_code=404,detail="Not Found")
    db.delete(question)
    db.commit()

@router.put("/{question_id}",response_model=QuestionResponse)
def put_question(question_id:int,data:QuestionCreate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    question=db.get(Question,question_id)
    if question is None or question.user_id!=current_user.id:
        raise HTTPException(status_code=404,detail="Not Found")
    question.title=data.title
    question.subject=data.subject
    db.commit()
    db.refresh(question)
    return question

@router.patch("/{question_id}",response_model=QuestionResponse)
def patch_question(question_id:int,data:QuestionUpdate,current_user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    question=db.get(Question,question_id)
    update_data=data.model_dump(exclude_unset=True)
    if question is None or question.user_id != current_user.id:
        raise HTTPException(status_code=404,detail="Not Found")
    if "title" in update_data:
        question.title=update_data["title"]
    if "subject" in update_data:
        question.subject=update_data["subject"]
    db.commit()
    db.refresh(question)
    return question