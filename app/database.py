from sqlalchemy import URL,create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker
from dotenv import load_dotenv
import os


class Base(DeclarativeBase):
    pass


load_dotenv()
user=os.getenv("DB_USER")
password=os.getenv("DB_PASSWORD")
host=os.getenv("DB_HOST")   
port=int(os.getenv("DB_PORT"))
name=os.getenv("DB_NAME")
url=URL.create(
    drivername="postgresql+psycopg2",
    username=user,
    password=password,
    host=host,
    port=port,
    database=name,
)
engine = create_engine(url)

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=True,
    bind=engine
)





