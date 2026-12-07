from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers.resources import router as resource_router

from app.models.resource import Resource

app = FastAPI(
    title="DevOps Learning Hub API"
)

Base.metadata.create_all(bind=engine)

app.include_router(resource_router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
