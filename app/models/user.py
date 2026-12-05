from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    username:Mapped[str]=mapped_column(String,nullable=False)
    email:Mapped[str]=mapped_column(String,nullable=False,unique=True)
    hashed_password:Mapped[str]=mapped_column(String,nullable=False)
    questions:Mapped[list["Question"]]=relationship("Question",back_populates="user")