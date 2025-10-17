from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal, Optional

# Proposal Schemas
class ProposalBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)

class ProposalCreate(ProposalBase):
    deadline: datetime

class ProposalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[datetime] = None

class ProposalResponse(ProposalBase):
    id: int
    created_at: datetime
    deadline: datetime
    status: Literal["active", "closed", "expired"]
    yes_count: int = 0
    no_count: int = 0
    abstain_count: int = 0
    
    class Config:
        from_attributes = True

# Vote Schemas
class VoteCreate(BaseModel):
    voter_name: str = Field(..., min_length=1, max_length=100)
    vote: Literal["yes", "no", "abstain"]

class VoteResponse(BaseModel):
    id: int
    proposal_id: int
    voter_name: str
    vote: Literal["yes", "no", "abstain"]
    voted_at: datetime
    
    class Config:
        from_attributes = True

# Close Proposal Schema
class ProposalClose(BaseModel):
    pass