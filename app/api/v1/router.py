from fastapi import APIRouter
from .endpoints import questions,learning_records,users,auth

api_router=APIRouter(
    prefix="/api/v1",
)

api_router.include_router(questions.router)
api_router.include_router(learning_records.router)
api_router.include_router(users.router)
api_router.include_router(auth.router)