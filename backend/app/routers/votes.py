from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app.database import get_db

router = APIRouter(
    prefix="/votes",
    tags=["votes"]
)

@router.delete("/{vote_id}")
def revoke_vote(vote_id: int, db: Session = Depends(get_db)):
    """Revoke a vote (only if proposal is still active)"""
    return crud.delete_vote(db, vote_id)