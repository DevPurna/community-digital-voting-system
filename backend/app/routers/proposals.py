from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/proposals",
    tags=["proposals"]
)

@router.post("/", response_model=schemas.ProposalResponse, status_code=status.HTTP_201_CREATED)
def create_proposal(proposal: schemas.ProposalCreate, db: Session = Depends(get_db)):
    """Create a new proposal for voting"""
    db_proposal = crud.create_proposal(db, proposal)
    result = crud.get_proposal_with_counts(db, db_proposal.id)
    
    response = schemas.ProposalResponse(
        id=result["proposal"].id,
        title=result["proposal"].title,
        description=result["proposal"].description,
        created_at=result["proposal"].created_at,
        deadline=result["proposal"].deadline,
        status=result["proposal"].status,
        yes_count=result["yes_count"],
        no_count=result["no_count"],
        abstain_count=result["abstain_count"]
    )
    return response

@router.get("/", response_model=List[schemas.ProposalResponse])
def get_proposals(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve all proposals (active, closed, and expired)"""
    proposals = crud.get_proposals(db, skip=skip, limit=limit)
    
    response_list = []
    for proposal in proposals:
        result = crud.get_proposal_with_counts(db, proposal.id)
        response_list.append(schemas.ProposalResponse(
            id=result["proposal"].id,
            title=result["proposal"].title,
            description=result["proposal"].description,
            created_at=result["proposal"].created_at,
            deadline=result["proposal"].deadline,
            status=result["proposal"].status,
            yes_count=result["yes_count"],
            no_count=result["no_count"],
            abstain_count=result["abstain_count"]
        ))
    
    return response_list

@router.get("/{proposal_id}", response_model=schemas.ProposalResponse)
def get_proposal(proposal_id: int, db: Session = Depends(get_db)):
    """View a specific proposal and current vote counts"""
    result = crud.get_proposal_with_counts(db, proposal_id)
    if not result:
        raise HTTPException(status_code=404, detail="Proposal not found")
    
    return schemas.ProposalResponse(
        id=result["proposal"].id,
        title=result["proposal"].title,
        description=result["proposal"].description,
        created_at=result["proposal"].created_at,
        deadline=result["proposal"].deadline,
        status=result["proposal"].status,
        yes_count=result["yes_count"],
        no_count=result["no_count"],
        abstain_count=result["abstain_count"]
    )

@router.post("/{proposal_id}/vote", response_model=schemas.VoteResponse, status_code=status.HTTP_201_CREATED)
def vote_on_proposal(proposal_id: int, vote: schemas.VoteCreate, db: Session = Depends(get_db)):
    """Submit a vote for a proposal"""
    db_vote = crud.create_vote(db, proposal_id, vote)
    return db_vote

@router.patch("/{proposal_id}/close", response_model=schemas.ProposalResponse)
def close_proposal(proposal_id: int, db: Session = Depends(get_db)):
    """Manually close a proposal (admin action)"""
    proposal = crud.close_proposal(db, proposal_id)
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
    
    result = crud.get_proposal_with_counts(db, proposal.id)
    return schemas.ProposalResponse(
        id=result["proposal"].id,
        title=result["proposal"].title,
        description=result["proposal"].description,
        created_at=result["proposal"].created_at,
        deadline=result["proposal"].deadline,
        status=result["proposal"].status,
        yes_count=result["yes_count"],
        no_count=result["no_count"],
        abstain_count=result["abstain_count"]
    )