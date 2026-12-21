from app.database import Base, engine, get_db
from app.routers.resources import router as resource_router
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

app = FastAPI(
    title="DevOps Learning Hub API"
)

Base.metadata.create_all(bind=engine)

app.include_router(resource_router)


@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Service unavailable"
        )
