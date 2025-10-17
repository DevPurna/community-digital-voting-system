from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import pytest

from app.main import app
from app.database import Base, get_db

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_proposal():
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    response = client.post(
        "/proposals/",
        json={
            "title": "Test Proposal",
            "description": "This is a test proposal",
            "deadline": deadline
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Proposal"
    assert data["status"] == "active"
    assert "id" in data

def test_get_all_proposals():
    # Create a proposal first
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    client.post(
        "/proposals/",
        json={
            "title": "Test Proposal",
            "description": "Description",
            "deadline": deadline
        }
    )
    
    response = client.get("/proposals/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1

def test_get_specific_proposal():
    # Create a proposal
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    create_response = client.post(
        "/proposals/",
        json={
            "title": "Specific Proposal",
            "description": "Description",
            "deadline": deadline
        }
    )
    proposal_id = create_response.json()["id"]
    
    # Get the proposal
    response = client.get(f"/proposals/{proposal_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == proposal_id
    assert data["title"] == "Specific Proposal"

def test_close_proposal():
    # Create an active proposal
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    create_response = client.post(
        "/proposals/",
        json={
            "title": "To Close",
            "description": "Description",
            "deadline": deadline
        }
    )
    proposal_id = create_response.json()["id"]
    
    # Close the proposal
    response = client.patch(f"/proposals/{proposal_id}/close")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "closed"

def test_expired_proposal_auto_status():
    # Create a proposal with past deadline
    past_deadline = (datetime.utcnow() - timedelta(days=1)).isoformat()
    create_response = client.post(
        "/proposals/",
        json={
            "title": "Expired Proposal",
            "description": "Description",
            "deadline": past_deadline
        }
    )
    proposal_id = create_response.json()["id"]
    
    # Get the proposal (should auto-update to expired)
    response = client.get(f"/proposals/{proposal_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "expired"

def test_vote_counts():
    # Create proposal
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    create_response = client.post(
        "/proposals/",
        json={
            "title": "Vote Count Test",
            "description": "Description",
            "deadline": deadline
        }
    )
    proposal_id = create_response.json()["id"]
    
    # Add votes
    client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "Alice", "vote": "yes"})
    client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "Bob", "vote": "yes"})
    client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "Charlie", "vote": "no"})
    
    # Check counts
    response = client.get(f"/proposals/{proposal_id}")
    data = response.json()
    assert data["yes_count"] == 2
    assert data["no_count"] == 1
    assert data["abstain_count"] == 0