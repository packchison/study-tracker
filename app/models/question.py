from sqlalchemy import Integer,String,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
from typing import Optional

class Question(Base):
    __tablename__="questions"

    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    title:Mapped[str]=mapped_column(String,nullable=False)
    subject:Mapped[str]=mapped_column(String,nullable=False)
    description:Mapped[Optional[str]]=mapped_column(String,nullable=True)
    user_id:Mapped[int]=mapped_column(Integer, ForeignKey("users.id",name="fk_questions_user_id_users"))
    user:Mapped["User"]=relationship("User",back_populates="questions")
    learning_records:Mapped[list["LearningRecord"]]=relationship("LearningRecord",back_populates="question")

   

