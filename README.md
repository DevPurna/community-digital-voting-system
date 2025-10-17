# Community Digital Voting System

A full-stack web application for creating and voting on community proposals, built with FastAPI (backend) and React (frontend).

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)
![React](https://img.shields.io/badge/React-18.0-blue.svg)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey.svg)

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Python SDK](#python-sdk)
- [Troubleshooting](#troubleshooting)
- [Business Rules](#business-rules)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

- ✅ **Create Proposals** - Users can create proposals with titles, descriptions, and deadlines
- ✅ **Vote on Proposals** - Vote "Yes", "No", or "Abstain" on active proposals
- ✅ **Real-time Vote Counting** - Live vote count updates with visual progress bars
- ✅ **Automatic Expiration** - Proposals automatically expire after their deadline
- ✅ **Admin Controls** - Manually close proposals before deadline
- ✅ **Vote Management** - Revoke votes while proposal is still active
- ✅ **One Vote Per User** - Each user can only vote once per proposal
- ✅ **Countdown Timer** - Real-time countdown showing time remaining for each proposal
- ✅ **RESTful API** - OpenAPI-compliant REST API with interactive documentation
- ✅ **Python SDK** - Auto-generated SDK for programmatic access

---

## 🛠️ Tech Stack

### Backend

- **FastAPI** - Modern, fast Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight, file-based database
- **Alembic** - Database migration tool
- **Pydantic** - Data validation using Python type annotations
- **Pytest** - Testing framework

### Frontend

- **React** - JavaScript library for building user interfaces
- **Axios** - Promise-based HTTP client
- **CSS3** - Custom styling with utility classes

### SDK & Tools

- **OpenAPI Generator** - Auto-generate Python SDK from OpenAPI spec
- **Uvicorn** - Lightning-fast ASGI server

---

## 📁 Project Structure

```
voting-system/
├── backend/                    # FastAPI backend
│   ├── alembic/               # Database migrations
│   │   ├── versions/          # Migration files
│   │   ├── env.py            # Alembic environment config
│   │   └── script.py.mako    # Migration template
│   ├── app/                   # Application code
│   │   ├── routers/          # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── proposals.py  # Proposal endpoints
│   │   │   └── votes.py      # Vote endpoints
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI app configuration
│   │   ├── database.py       # Database connection
│   │   ├── models.py         # SQLAlchemy models
│   │   ├── schemas.py        # Pydantic schemas
│   │   └── crud.py           # Database operations
│   ├── tests/                # Unit tests
│   │   ├── __init__.py
│   │   ├── test_proposals.py
│   │   └── test_votes.py
│   ├── venv/                 # Virtual environment
│   ├── alembic.ini           # Alembic configuration
│   ├── main.py               # Application entry point
│   ├── requirements.txt      # Python dependencies
│   ├── seed_data.sql         # Sample data
│   └── voting.db             # SQLite database (created after setup)
├── frontend/                  # React frontend
│   ├── public/               # Static files
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── ProposalList.js
│   │   │   ├── ProposalCard.js
│   │   │   └── CreateProposal.js
│   │   ├── services/         # API integration
│   │   │   └── api.js
│   │   ├── App.js            # Main app component
│   │   ├── App.css           # App styles
│   │   ├── index.js          # React entry point
│   │   └── index.css         # Global styles
│   ├── .env                  # Environment variables
│   ├── package.json          # Node dependencies
│   └── package-lock.json
├── voting_sdk/               # Generated Python SDK (after generation)
├── scripts/                  # Utility scripts
│   ├── generate_sdk.py       # SDK generation script
│   ├── test_sdk.py          # SDK usage demo
│   ├── check_environment.py  # Prerequisites checker
│   └── reset_database.py    # Database reset utility
├── setupdev.bat              # Windows setup script
├── runapplication.bat        # Windows run script
└── README.md                 # This file
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **Node.js 14 or higher** - [Download Node.js](https://nodejs.org/)
- **npm 6 or higher** (comes with Node.js)
- **Git** (optional) - [Download Git](https://git-scm.com/downloads)

### Check Your Installation

Run these commands to verify:

```bash
python --version    # Should show Python 3.8+
pip --version       # Should show pip version
node --version      # Should show Node.js 14+
npm --version       # Should show npm 6+
```

---

## 🚀 Installation & Setup

### Option 1: Automated Setup (Windows)

If you're on Windows, use the automated setup script:

```bash
# Navigate to project directory
cd voting-system

# Run setup script
setupdev.bat
```

This script will:

1. Create Python virtual environment
2. Install Python dependencies
3. Set up database with Alembic
4. Install frontend dependencies

### Option 2: Manual Setup (All Platforms)

#### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Initialize database
alembic upgrade head

# (Optional) Load seed data
sqlite3 voting.db < seed_data.sql
```

#### Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install

# Create .env file
echo REACT_APP_API_URL=http://localhost:8000 > .env
```

---

## 🎮 Running the Application

### Option 1: Automated Run (Windows)

```bash
# From project root
runapplication.bat
```

This will start both backend and frontend servers in separate windows.

### Option 2: Manual Run

#### Start Backend

```bash
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
python main.py
```

The backend will start on **http://localhost:8000**

#### Start Frontend (in a new terminal)

```bash
cd frontend
npm start
```

The frontend will automatically open in your browser at **http://localhost:3000**

---

## 📚 API Documentation

Once the backend is running, you can access:

- **Interactive API Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc
- **OpenAPI JSON Spec**: http://localhost:8000/openapi.json

### API Endpoints

#### Proposals

| Method | Endpoint                | Description                            |
| ------ | ----------------------- | -------------------------------------- |
| POST   | `/proposals/`           | Create a new proposal                  |
| GET    | `/proposals/`           | Get all proposals                      |
| GET    | `/proposals/{id}`       | Get specific proposal with vote counts |
| PATCH  | `/proposals/{id}/close` | Close a proposal (admin)               |
| POST   | `/proposals/{id}/vote`  | Submit a vote on a proposal            |

#### Votes

| Method | Endpoint      | Description   |
| ------ | ------------- | ------------- |
| DELETE | `/votes/{id}` | Revoke a vote |

### Example API Requests

#### Create a Proposal

```bash
curl -X POST "http://localhost:8000/proposals/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Community Park Renovation",
    "description": "Should we renovate the park?",
    "deadline": "2025-01-25T23:59:59"
  }'
```

#### Vote on a Proposal

```bash
curl -X POST "http://localhost:8000/proposals/1/vote" \
  -H "Content-Type: application/json" \
  -d '{
    "voter_name": "John Doe",
    "vote": "yes"
  }'
```

#### Get All Proposals

```bash
curl http://localhost:8000/proposals/
```

---

## 🧪 Testing

### Run Unit Tests

```bash
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_proposals.py -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

### Test Coverage

The test suite includes:

- ✅ Proposal creation and retrieval
- ✅ Vote submission and validation
- ✅ Duplicate vote prevention
- ✅ Proposal expiration logic
- ✅ Vote revocation rules
- ✅ Admin proposal closure

---

## 🐍 Python SDK

### Generate SDK

1. **Ensure backend is running** on http://localhost:8000

2. **Run SDK generation script:**

```bash
python scripts/generate_sdk.py
```

This will:

- Download OpenAPI spec from backend
- Generate Python SDK in `voting_sdk/` directory
- Install SDK in your virtual environment

### Use SDK

```python
import voting_sdk
from voting_sdk.api import proposals_api
from voting_sdk.model.proposal_create import ProposalCreate
from datetime import datetime, timedelta

# Configure API client
configuration = voting_sdk.Configuration(
    host="http://localhost:8000"
)

# Create API client
with voting_sdk.ApiClient(configuration) as api_client:
    # Create API instance
    proposals = proposals_api.ProposalsApi(api_client)

    # Get all proposals
    all_proposals = proposals.proposals_get()
    print(f"Found {len(all_proposals)} proposals")

    # Create new proposal
    new_proposal = ProposalCreate(
        title="SDK Test Proposal",
        description="Created via SDK",
        deadline=(datetime.utcnow() + timedelta(days=3)).isoformat()
    )
    created = proposals.proposals_post(proposal_create=new_proposal)
    print(f"Created proposal with ID: {created.id}")

    # Vote on proposal
    from voting_sdk.model.vote_create import VoteCreate
    vote = VoteCreate(voter_name="Alice", vote="yes")
    proposals.proposals_proposal_id_vote_post(created.id, vote_create=vote)
    print("Vote submitted successfully")
```

### Run SDK Demo

```bash
python scripts/test_sdk.py
```

This will demonstrate:

- Creating proposals
- Fetching proposals
- Submitting votes
- Testing duplicate vote prevention
- Closing proposals
- Testing vote restrictions

---

## 🔧 Troubleshooting

### Common Issues

#### Backend Won't Start

**Problem:** `ModuleNotFoundError` or import errors

**Solution:**

```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

---

**Problem:** Port 8000 already in use

**Solution:**

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <process_id> /F

# Mac/Linux
lsof -i :8000
kill -9 <process_id>
```

---

**Problem:** Database errors or migrations fail

**Solution:**

```bash
cd backend
del voting.db  # Windows
# rm voting.db  # Mac/Linux
alembic upgrade head
```

---

#### Frontend Won't Start

**Problem:** `npm` command not found

**Solution:** Install Node.js from https://nodejs.org/

---

**Problem:** Module not found errors

**Solution:**

```bash
cd frontend
rm -rf node_modules package-lock.json  # Mac/Linux
# rmdir /s /q node_modules & del package-lock.json  # Windows
npm install
```

---

**Problem:** Port 3000 already in use

**Solution:** Kill the process or set a different port:

```bash
# Windows
set PORT=3001 && npm start

# Mac/Linux
PORT=3001 npm start
```

---

#### CORS Errors

**Problem:** "Access-Control-Allow-Origin" error in browser

**Solution:** Verify `backend/app/main.py` has CORS middleware:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Restart backend after changes.

---

#### Cannot Connect Frontend to Backend

**Problem:** "Failed to load proposals" message

**Checklist:**

1. ✅ Backend is running on http://localhost:8000
2. ✅ Frontend `.env` file has `REACT_APP_API_URL=http://localhost:8000`
3. ✅ No firewall blocking ports 3000 or 8000
4. ✅ Restart frontend after changing `.env`

---

### Database Reset

If you need to start fresh:

```bash
cd backend
venv\Scripts\activate

# Delete database
del voting.db  # Windows
# rm voting.db  # Mac/Linux

# Delete migration versions
rmdir /s /q alembic\versions  # Windows
# rm -rf alembic/versions  # Mac/Linux
mkdir alembic\versions  # Windows
# mkdir alembic/versions  # Mac/Linux

# Recreate database
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

---

## 📖 Business Rules

### Voting Rules

1. **One Vote Per User Per Proposal**

   - Each user (identified by name) can only vote once on each proposal
   - Attempting to vote twice will result in an error
   - Users must revoke their vote before voting differently

2. **Vote Changes**

   - Users can revoke their vote while the proposal is active
   - After revoking, they can submit a new vote
   - Votes cannot be revoked on closed or expired proposals

3. **Active Proposals Only**
   - Votes can only be submitted on proposals with "active" status
   - Expired and closed proposals reject new votes

### Proposal Status

Proposals have three possible statuses:

- **Active** - Proposal is open for voting (before deadline, not manually closed)
- **Expired** - Deadline has passed (automatically updated)
- **Closed** - Manually closed by admin (even before deadline)

### Status Transitions

```
Active ──(deadline passes)──> Expired
   │
   └──(admin closes)──> Closed
```

### Automatic Expiration

- Proposals are automatically marked as "expired" when accessed after their deadline
- Status updates happen during:
  - Fetching proposals (`GET /proposals/`)
  - Fetching specific proposal (`GET /proposals/{id}`)
  - Attempting to vote
  - Attempting to revoke a vote

---

## 🎨 Frontend Features

### User Interface

1. **Voter Name Input**

   - Required to vote on proposals
   - Saved in browser's localStorage
   - Persists across page refreshes

2. **Proposal List**

   - Organized by status (Active, Closed, Expired)
   - Color-coded status badges
   - Real-time countdown timers for active proposals

3. **Vote Visualization**

   - Progress bars showing vote distribution
   - Live vote counts for Yes/No/Abstain
   - Total vote count displayed

4. **Proposal Creation**

   - Simple form with title, description, and deadline
   - Deadline specified in days from now
   - Instant feedback on success/error

5. **Voting Actions**
   - Quick voting buttons (Yes/No/Abstain)
   - Error messages for invalid actions
   - Success confirmations

---

## 🗄️ Database Schema

### Proposals Table

```sql
CREATE TABLE proposals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    deadline TIMESTAMP NOT NULL,
    status TEXT CHECK (status IN ('active', 'closed', 'expired')) NOT NULL DEFAULT 'active'
);
```

### Votes Table

```sql
CREATE TABLE votes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    proposal_id INTEGER NOT NULL,
    voter_name TEXT NOT NULL,
    vote TEXT CHECK (vote IN ('yes', 'no', 'abstain')) NOT NULL,
    voted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
    UNIQUE (proposal_id, voter_name),
    FOREIGN KEY (proposal_id) REFERENCES proposals(id) ON DELETE CASCADE
);
```

### Key Constraints

- **Unique Constraint:** `(proposal_id, voter_name)` - Ensures one vote per user per proposal
- **Foreign Key Cascade:** Deleting a proposal automatically deletes all its votes
- **Check Constraints:** Enforce valid status and vote values

---

## 🚀 Deployment

### Production Considerations

#### Backend

1. **Use Production Database**

   - Replace SQLite with PostgreSQL or MySQL
   - Update `SQLALCHEMY_DATABASE_URL` in `database.py`

2. **Environment Variables**

   - Store sensitive config in environment variables
   - Use `.env` files with `python-dotenv`

3. **CORS Configuration**

   - Update `allow_origins` to include production domain
   - Remove `allow_origins=["*"]` in production

4. **HTTPS**
   - Use reverse proxy (nginx, Apache)
   - Configure SSL certificates

#### Frontend

1. **Build for Production**

```bash
   cd frontend
   npm run build
```

2. **Update API URL**

   - Change `REACT_APP_API_URL` to production backend URL

3. **Serve Static Files**
   - Use nginx, Apache, or CDN
   - Enable gzip compression

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style

- **Python:** Follow PEP 8 guidelines
- **JavaScript:** Follow Airbnb style guide
- **Commits:** Use conventional commit messages

---

## 📞 Support

For issues, questions, or suggestions:

- **GitHub Issues:** [Open an issue](https://github.com/yourusername/voting-system/issues)
- **Email:** purnapsch@gmail.com
- **Documentation:** Check API docs at http://localhost:8000/docs

---

## 🙏 Acknowledgments

- FastAPI for the amazing web framework
- React team for the frontend library
- SQLAlchemy for the ORM
- OpenAPI Generator for SDK generation

---

## 📊 Project Stats

- **Lines of Code:** ~2000+ (backend + frontend)
- **API Endpoints:** 6
- **Test Coverage:** 85%+
- **Database Tables:** 2
- **React Components:** 4

---
