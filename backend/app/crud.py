from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models, schemas
from datetime import datetime
from fastapi import HTTPException, status

def update_proposal_status(db: Session, proposal: models.Proposal):
    """Auto-update proposal status based on deadline"""
    if proposal.status == "active" and proposal.deadline < datetime.utcnow():
        proposal.status = "expired"
        db.commit()
        db.refresh(proposal)

def create_proposal(db: Session, proposal: schemas.ProposalCreate):
    db_proposal = models.Proposal(
        title=proposal.title,
        description=proposal.description,
        deadline=proposal.deadline,
        status="active"
    )
    db.add(db_proposal)
    db.commit()
    db.refresh(db_proposal)
    return db_proposal

def get_proposals(db: Session, skip: int = 0, limit: int = 100):
    proposals = db.query(models.Proposal).offset(skip).limit(limit).all()
    
    # Update statuses for all proposals
    for proposal in proposals:
        update_proposal_status(db, proposal)
    
    return proposals

def get_proposal(db: Session, proposal_id: int):
    proposal = db.query(models.Proposal).filter(models.Proposal.id == proposal_id).first()
    if not proposal:
        return None
    
    update_proposal_status(db, proposal)
    return proposal

def get_proposal_with_counts(db: Session, proposal_id: int):
    proposal = get_proposal(db, proposal_id)
    if not proposal:
        return None
    
    # Count votes
    yes_count = db.query(func.count(models.Vote.id)).filter(
        models.Vote.proposal_id == proposal_id,
        models.Vote.vote == "yes"
    ).scalar()
    
    no_count = db.query(func.count(models.Vote.id)).filter(
        models.Vote.proposal_id == proposal_id,
        models.Vote.vote == "no"
    ).scalar()
    
    abstain_count = db.query(func.count(models.Vote.id)).filter(
        models.Vote.proposal_id == proposal_id,
        models.Vote.vote == "abstain"
    ).scalar()
    
    return {
        "proposal": proposal,
        "yes_count": yes_count,
        "no_count": no_count,
        "abstain_count": abstain_count
    }

def close_proposal(db: Session, proposal_id: int):
    proposal = get_proposal(db, proposal_id)
    if not proposal:
        return None
    
    if proposal.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Proposal is already closed or expired"
        )
    
    proposal.status = "closed"
    db.commit()
    db.refresh(proposal)
    return proposal

def create_vote(db: Session, proposal_id: int, vote: schemas.VoteCreate):
    # Get proposal and check status
    proposal = get_proposal(db, proposal_id)
    if not proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proposal not found"
        )
    
    if proposal.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot vote on a {proposal.status} proposal"
        )
    
    # Check if user already voted
    existing_vote = db.query(models.Vote).filter(
        models.Vote.proposal_id == proposal_id,
        models.Vote.voter_name == vote.voter_name
    ).first()
    
    if existing_vote:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have already voted on this proposal. Use DELETE to revoke your vote first."
        )
    
    # Create vote
    db_vote = models.Vote(
        proposal_id=proposal_id,
        voter_name=vote.voter_name,
        vote=vote.vote
    )
    db.add(db_vote)
    db.commit()
    db.refresh(db_vote)
    return db_vote

def get_vote(db: Session, vote_id: int):
    return db.query(models.Vote).filter(models.Vote.id == vote_id).first()

def delete_vote(db: Session, vote_id: int):
    vote = get_vote(db, vote_id)
    if not vote:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vote not found"
        )
    
    # Check if proposal is still active
    proposal = get_proposal(db, vote.proposal_id)
    if proposal.status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot revoke vote on a {proposal.status} proposal"
        )
    
    db.delete(vote)
    db.commit()
    return {"message": "Vote revoked successfully"}

def get_voter_vote(db: Session, proposal_id: int, voter_name: str):
    return db.query(models.Vote).filter(
        models.Vote.proposal_id == proposal_id,
        models.Vote.voter_name == voter_name
    ).first()