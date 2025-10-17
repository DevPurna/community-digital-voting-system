from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import pytest

from app.main import app
from app.database import Base, get_db

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_votes.db"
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

def create_test_proposal():
    deadline = (datetime.utcnow() + timedelta(days=2)).isoformat()
    response = client.post(
        "/proposals/",
        json={
            "title": "Test Proposal",
            "description": "Description",
            "deadline": deadline
        }
    )
    return response.json()["id"]

def test_submit_vote():
    proposal_id = create_test_proposal()
    
    response = client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "yes"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["voter_name"] == "TestUser"
    assert data["vote"] == "yes"
    assert data["proposal_id"] == proposal_id

def test_duplicate_vote_rejected():
    proposal_id = create_test_proposal()
    
    # First vote
    client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "yes"}
    )
    
    # Second vote by same user
    response = client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "no"}
    )
    assert response.status_code == 400
    assert "already voted" in response.json()["detail"].lower()

def test_vote_on_expired_proposal_rejected():
    # Create expired proposal
    past_deadline = (datetime.utcnow() - timedelta(days=1)).isoformat()
    response = client.post(
        "/proposals/",
        json={
            "title": "Expired Proposal",
            "description": "Description",
            "deadline": past_deadline
        }
    )
    proposal_id = response.json()["id"]
    
    # Try to vote
    response = client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "yes"}
    )
    assert response.status_code == 400
    assert "expired" in response.json()["detail"].lower()

def test_revoke_vote():
    proposal_id = create_test_proposal()
    
    # Submit vote
    vote_response = client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "yes"}
    )
    vote_id = vote_response.json()["id"]
    
    # Revoke vote
    response = client.delete(f"/votes/{vote_id}")
    assert response.status_code == 200
    assert "revoked" in response.json()["message"].lower()

def test_revoke_vote_on_closed_proposal():
    proposal_id = create_test_proposal()
    
    # Submit vote
    vote_response = client.post(
        f"/proposals/{proposal_id}/vote",
        json={"voter_name": "TestUser", "vote": "yes"}
    )
    vote_id = vote_response.json()["id"]
    
    # Close proposal
    client.patch(f"/proposals/{proposal_id}/close")
    
    # Try to revoke vote
    response = client.delete(f"/votes/{vote_id}")
    assert response.status_code == 400
    assert "closed" in response.json()["detail"].lower()

def test_vote_types():
    proposal_id = create_test_proposal()
    
    # Test yes vote
    response1 = client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "User1", "vote": "yes"})
    assert response1.status_code == 201
    
    # Test no vote
    response2 = client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "User2", "vote": "no"})
    assert response2.status_code == 201
    
    # Test abstain vote
    response3 = client.post(f"/proposals/{proposal_id}/vote", json={"voter_name": "User3", "vote": "abstain"})
    assert response3.status_code == 201