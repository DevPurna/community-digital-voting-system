from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import proposals, votes
from app.database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Community Digital Voting System",
    description="A system for creating and voting on community proposals",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Changed to allow all origins for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(proposals.router)
app.include_router(votes.router)

@app.get("/")
def read_root():
    return {"message": "Community Digital Voting System API"}