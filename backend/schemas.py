from pydantic import BaseModel, EmailStr
from typing import List
from datetime import datetime


# ── Auth ──────────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# ── Documents ─────────────────────────────────────────────────────────────────

class DocumentResponse(BaseModel):
    id: int
    user_id: int
    filename: str
    created_at: datetime

    model_config = {"from_attributes": True}


class DocumentDetailResponse(DocumentResponse):
    extracted_text: str


# ── AI / Search ───────────────────────────────────────────────────────────────

class AskRequest(BaseModel):
    question: str


class SourceChunk(BaseModel):
    chunk: str
    score: float


class AskResponse(BaseModel):
    answer: str
    sources: List[SourceChunk]


class ActionResponse(BaseModel):
    result: str


# ── Chat History ──────────────────────────────────────────────────────────────

class ChatHistoryResponse(BaseModel):
    id: int
    question: str
    answer: str
    created_at: datetime

    model_config = {"from_attributes": True}
