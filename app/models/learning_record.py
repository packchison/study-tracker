from sqlalchemy import Integer,ForeignKey,DateTime,Boolean
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base

class LearningRecord(Base):
    __tablename__="learning_records"

    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    question_id:Mapped[int]=mapped_column(Integer,ForeignKey("questions.id",name="fk_learning_records_question_id_questions"),nullable=False)
    studied_at:Mapped[DateTime]=mapped_column(DateTime,nullable=False)
    result:Mapped[Boolean]=mapped_column(Boolean,nullable=False)
    duration:Mapped[Integer]=mapped_column(Integer,nullable=False)
    question:Mapped["Question"]=relationship("Question",back_populates="learning_records")

