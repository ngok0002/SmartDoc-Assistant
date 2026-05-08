from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, documents, ai

# Create all tables on startup (safe to call even if tables already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SmartDoc AI Platform",
    description="AI-assisted document search for technical PDFs",
    version="1.0.0",
)

# Allow the Vite dev server (port 5173) and any local origin to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(documents.router, prefix="/documents", tags=["documents"])
app.include_router(ai.router, prefix="/documents", tags=["ai"])


@app.get("/")
def root():
    return {"message": "SmartDoc AI Platform API", "docs": "/docs"}
