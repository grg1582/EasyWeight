from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from ..db import get_db

router = APIRouter(tags=["health"])


@router.get("/health")
def health(db: Session = Depends(get_db)):
    """Is the API up, and can it reach the database? For CI and for checking by hand"""
    db.execute(text("select 1"))
    return {"status": "ok"}


@router.get("/health/live")
def live():
    """Is the API up? Doesn't touch the database, so the checks that Docker and
    the host run every few seconds let a serverless database (Neon) go to
    sleep instead of keeping it awake around the clock"""
    return {"status": "ok"}
