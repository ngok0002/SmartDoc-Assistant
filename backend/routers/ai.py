from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import models
import schemas
import auth as auth_utils
from utils.search import (
    split_text_into_chunks,
    retrieve_relevant_chunks,
    generate_simple_answer,
    summarise_document,
    generate_simple_faq,
    generate_key_points,
    explain_document_simply,
)

router = APIRouter()


def _require_doc(document_id: int, user_id: int, db: Session) -> models.Document:
    """Fetch a document owned by this user or raise 404."""
    doc = (
        db.query(models.Document)
        .filter(models.Document.id == document_id, models.Document.user_id == user_id)
        .first()
    )
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc


@router.post("/{document_id}/ask", response_model=schemas.AskResponse)
def ask_question(
    document_id: int,
    body: schemas.AskRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    """Answer a question about a document using TF-IDF + cosine similarity."""
    doc = _require_doc(document_id, current_user.id, db)

    chunks = split_text_into_chunks(doc.extracted_text)
    relevant = retrieve_relevant_chunks(body.question, chunks, top_k=3)
    answer = generate_simple_answer(relevant)

    # Persist to chat history so the frontend can show a conversation timeline
    db.add(models.ChatHistory(
        user_id=current_user.id,
        document_id=document_id,
        question=body.question,
        answer=answer,
    ))
    db.commit()

    return {
        "answer": answer,
        "sources": [{"chunk": r["chunk"], "score": r["score"]} for r in relevant],
    }


@router.post("/{document_id}/summarise", response_model=schemas.ActionResponse)
def summarise(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    doc = _require_doc(document_id, current_user.id, db)
    return {"result": summarise_document(split_text_into_chunks(doc.extracted_text))}


@router.post("/{document_id}/faq", response_model=schemas.ActionResponse)
def faq(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    doc = _require_doc(document_id, current_user.id, db)
    return {"result": generate_simple_faq(split_text_into_chunks(doc.extracted_text))}


@router.post("/{document_id}/key-points", response_model=schemas.ActionResponse)
def key_points(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    doc = _require_doc(document_id, current_user.id, db)
    return {"result": generate_key_points(split_text_into_chunks(doc.extracted_text))}


@router.post("/{document_id}/explain-simple", response_model=schemas.ActionResponse)
def explain_simple(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    doc = _require_doc(document_id, current_user.id, db)
    return {"result": explain_document_simply(split_text_into_chunks(doc.extracted_text))}


@router.get("/{document_id}/history", response_model=List[schemas.ChatHistoryResponse])
def get_history(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user),
):
    """Return the full question/answer history for a document."""
    _require_doc(document_id, current_user.id, db)
    return (
        db.query(models.ChatHistory)
        .filter(
            models.ChatHistory.document_id == document_id,
            models.ChatHistory.user_id == current_user.id,
        )
        .order_by(models.ChatHistory.created_at.asc())
        .all()
    )
