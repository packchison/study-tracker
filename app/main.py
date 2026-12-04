from fastapi import FastAPI
from .api.v1.router import api_router
from app.database import Base,engine
from app.models.question import Question

app=FastAPI(title="study-tracker",version="0.1.0")


health_response={
    "status":"ok"
}

app.include_router(api_router)
@app.get("/")
def check_json():
    return {
        "name":app.title,
        "version":app.version
    }

@app.get("/health")
def health_check():
    return health_response
