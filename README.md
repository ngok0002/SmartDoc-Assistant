# SmartDoc AI Platform

AI-assisted document search for technical PDFs. Upload a PDF, ask questions in plain English, and receive source-grounded answers powered by TF-IDF similarity search — no external LLM, no cloud API required.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18 + Vite + Tailwind CSS |
| Backend | Python FastAPI |
| Database | SQLite (via SQLAlchemy) |
| Auth | Email/password + JWT |
| PDF extraction | PyMuPDF (fitz) |
| Search | scikit-learn TF-IDF + cosine similarity |

## Project Structure

```
SmartDoc-Assistant/
├── backend/                 # FastAPI app
│   ├── main.py              # App entry point
│   ├── database.py          # SQLite / SQLAlchemy setup
│   ├── models.py            # User, Document, ChatHistory tables
│   ├── schemas.py           # Pydantic request/response models
│   ├── auth.py              # JWT helpers
│   ├── requirements.txt
│   ├── routers/
│   │   ├── auth.py          # POST /auth/register, /login, GET /auth/me
│   │   ├── documents.py     # CRUD for documents
│   │   └── ai.py            # /ask, /summarise, /faq, /key-points, /explain-simple
│   └── utils/
│       ├── pdf.py           # PyMuPDF extraction
│       └── search.py        # TF-IDF + cosine similarity
│
├── frontend/                # React app
│   ├── src/
│   │   ├── App.jsx
│   │   ├── api/client.js    # Axios instance with JWT interceptor
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── LoadingSpinner.jsx
│   │   │   └── SourceCard.jsx
│   │   └── pages/
│   │       ├── Home.jsx
│   │       ├── Login.jsx
│   │       ├── Register.jsx
│   │       ├── Dashboard.jsx
│   │       └── DocumentChat.jsx
│   ├── package.json
│   └── vite.config.js
│
├── legacy/                  # Original Streamlit prototype (reference only)
│   ├── app.py
│   └── requirements.txt
│
└── assets/                  # Screenshots, diagrams
```

## Setup

### 1. Backend

```bash
cd backend

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the API server (creates smartdoc.db automatically on first run)
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.
Interactive API docs: `http://localhost:8000/docs`

### 2. Frontend

```bash
cd frontend

# Install Node dependencies
npm install

# Start the Vite dev server
npm run dev
```

Open `http://localhost:5173` in your browser.

> The Vite dev server proxies `/auth` and `/documents` requests to `http://localhost:8000` automatically, so no CORS configuration is needed during development.

## API Endpoints

### Auth
| Method | Path | Description |
|---|---|---|
| POST | `/auth/register` | Register a new account |
| POST | `/auth/login` | Login, returns JWT |
| GET | `/auth/me` | Current user profile |

### Documents
| Method | Path | Description |
|---|---|---|
| POST | `/documents/upload` | Upload a PDF |
| GET | `/documents` | List all documents |
| GET | `/documents/{id}` | Get document + text |
| DELETE | `/documents/{id}` | Delete document |

### AI / Search
| Method | Path | Description |
|---|---|---|
| POST | `/documents/{id}/ask` | Ask a question (TF-IDF search) |
| POST | `/documents/{id}/summarise` | Generate a summary |
| POST | `/documents/{id}/faq` | Generate FAQ |
| POST | `/documents/{id}/key-points` | Extract key points |
| POST | `/documents/{id}/explain-simple` | Plain-language explanation |
| GET | `/documents/{id}/history` | Chat history for a document |

## How Search Works

```
User question
      ↓
Split document into 120-word chunks
      ↓
TF-IDF vectorise all chunks + question
      ↓
Cosine similarity: question vs each chunk
      ↓
Top-3 chunks ranked by similarity score
      ↓
Best chunk → answer   |   All chunks → source evidence cards
```

## Legacy Streamlit Version

The original single-file prototype is preserved in `legacy/app.py`. Run it with:

```bash
cd legacy
pip install -r requirements.txt
streamlit run app.py
```
