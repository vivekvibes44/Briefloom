# Briefloom

Briefloom is a local-first AI research assistant that helps users search, analyze, and synthesize information from their authorized local files and folders.

It presents research findings with supporting evidence and citations, allows users to review and refine those findings, and generates editable reports and PowerPoint presentations after explicit user approval.

## Project Status

**Current milestone:** Milestone 0 — Foundation

The initial backend and frontend foundations, database setup, migrations, logging, and automated tests are in place.

## Technology Stack

### Backend
- Python 3.12
- FastAPI
- SQLAlchemy
- Alembic
- SQLite
- Pytest
- Ruff

### Frontend
- React
- TypeScript
- Vite
- Vitest
- React Testing Library

### Planned AI and Processing Components
- LangGraph
- Groq LLM
- Ollama embeddings
- FAISS
- Local document extraction and privacy processing

## Project Structure

```text
Briefloom/
├── backend/
│   ├── app/
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   └── requirements.txt
├── frontend/
├── data/
├── docs/
├── scripts/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Local Development Setup

### Prerequisites
- Python 3.12
- Node.js and npm
- Git

### Backend

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r backend\requirements.txt

Copy-Item .env.example .env

$env:PYTHONPATH = "backend"
cd backend
alembic upgrade head
uvicorn app.main:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### Frontend

Open another terminal at the repository root:

```powershell
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

## Verification

From the repository root:

```powershell
pytest -v
ruff check backend
```

From the frontend directory:

```powershell
npm run test
npm run lint
npm run build
```

## Project Principles

- Local-first file access and processing.
- Explicit user authorization for sensitive operations.
- Privacy-aware document handling.
- Evidence-backed research findings.
- User approval before report and presentation generation.
- Modular architecture with testable components.

## Scope

The initial implementation focuses on local files and folders. SharePoint integration and scanned PDF OCR are outside the current MVP scope.

## License

To be determined.
