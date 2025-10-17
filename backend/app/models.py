from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Proposal(Base):
    __tablename__ = "proposals"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Added nullable=False
    deadline = Column(DateTime, nullable=False)
    status = Column(String, nullable=False, default="active")
    
    votes = relationship("Vote", back_populates="proposal", cascade="all, delete-orphan")
    
    __table_args__ = (
        CheckConstraint("status IN ('active', 'closed', 'expired')", name="check_status"),
    )

class Vote(Base):
    __tablename__ = "votes"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    proposal_id = Column(Integer, ForeignKey("proposals.id", ondelete="CASCADE"), nullable=False)
    voter_name = Column(String, nullable=False)
    vote = Column(String, nullable=False)
    voted_at = Column(DateTime, default=datetime.utcnow, nullable=False)  # Added nullable=False
    
    proposal = relationship("Proposal", back_populates="votes")
    
    __table_args__ = (
        UniqueConstraint('proposal_id', 'voter_name', name='unique_voter_per_proposal'),
        CheckConstraint("vote IN ('yes', 'no', 'abstain')", name="check_vote"),
    )