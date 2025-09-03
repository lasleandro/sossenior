from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import os
import json
from datetime import datetime

from .database import get_db, create_tables
from .models.contact import ContactSubmission
from .config import settings

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="SOS Senior - Landing page and contact form API"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# Pydantic models for request/response
class ContactSubmissionBase(BaseModel):
    respondent_type: str
    age_range: str
    income_range: str
    difficult_tasks: Optional[List[str]] = []
    other_task: Optional[str] = None
    would_use_service: str
    preferred_access: str
    email: EmailStr
    whatsapp: Optional[str] = None
    notification_preference: Optional[str] = None
    additional_suggestions: Optional[str] = None
    urgency_level: Optional[str] = None

class ContactSubmissionResponse(BaseModel):
    id: int
    respondent_type: str
    age_range: str
    income_range: str
    difficult_tasks: List[str]
    other_task: Optional[str]
    would_use_service: str
    preferred_access: str
    email: str
    whatsapp: Optional[str]
    notification_preference: Optional[str]
    additional_suggestions: Optional[str]
    urgency_level: Optional[str]
    created_at: datetime

class ContactStats(BaseModel):
    total_submissions: int
    respondent_type: dict
    service_interest: dict
    preferred_access: dict
    urgency_level: dict
    notification_preference: dict

# Routes
@app.get("/")
async def read_root():
    """Serve the main landing page"""
    return FileResponse("src/static/index.html")

@app.post("/api/contact", response_model=dict)
async def submit_contact_form(
    submission: ContactSubmissionBase,
    db: Session = Depends(get_db)
):
    """Handle contact form submission"""
    try:
        # Create new contact submission
        db_submission = ContactSubmission(
            respondent_type=submission.respondent_type,
            age_range=submission.age_range,
            income_range=submission.income_range,
            difficult_tasks=json.dumps(submission.difficult_tasks) if submission.difficult_tasks else None,
            other_task=submission.other_task,
            would_use_service=submission.would_use_service,
            preferred_access=submission.preferred_access,
            email=submission.email,
            whatsapp=submission.whatsapp,
            notification_preference=submission.notification_preference,
            additional_suggestions=submission.additional_suggestions,
            urgency_level=submission.urgency_level
        )

        db.add(db_submission)
        db.commit()
        db.refresh(db_submission)

        return {
            "message": "Pesquisa enviada com sucesso! Obrigado por seu interesse no SOS Sênior.",
            "id": db_submission.id
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro interno do servidor: {str(e)}")

@app.get("/api/contact", response_model=List[ContactSubmissionResponse])
async def get_contact_submissions(db: Session = Depends(get_db)):
    """Get all contact submissions (for admin purposes)"""
    try:
        submissions = db.query(ContactSubmission).order_by(ContactSubmission.created_at.desc()).all()
        return submissions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar submissões: {str(e)}")

@app.get("/api/contact/{submission_id}", response_model=ContactSubmissionResponse)
async def get_contact_submission(submission_id: int, db: Session = Depends(get_db)):
    """Get a specific contact submission"""
    try:
        submission = db.query(ContactSubmission).filter(ContactSubmission.id == submission_id).first()
        if not submission:
            raise HTTPException(status_code=404, detail="Submissão não encontrada")
        return submission
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar submissão: {str(e)}")

@app.get("/api/contact/stats", response_model=ContactStats)
async def get_contact_stats(db: Session = Depends(get_db)):
    """Get basic statistics about contact submissions"""
    try:
        total_submissions = db.query(ContactSubmission).count()

        # Count by respondent type
        idoso_count = db.query(ContactSubmission).filter(ContactSubmission.respondent_type == 'idoso').count()
        familiar_count = db.query(ContactSubmission).filter(ContactSubmission.respondent_type == 'familiar').count()

        # Count by service interest
        interested_count = db.query(ContactSubmission).filter(ContactSubmission.would_use_service == 'sim').count()
        maybe_count = db.query(ContactSubmission).filter(ContactSubmission.would_use_service == 'talvez').count()
        not_interested_count = db.query(ContactSubmission).filter(ContactSubmission.would_use_service == 'nao').count()

        # Count by preferred access
        presencial_count = db.query(ContactSubmission).filter(ContactSubmission.preferred_access == 'presencial').count()
        online_count = db.query(ContactSubmission).filter(ContactSubmission.preferred_access == 'online').count()
        indiferente_count = db.query(ContactSubmission).filter(ContactSubmission.preferred_access == 'indiferente').count()

        # Count by urgency level
        urgency_stats = {}
        urgency_levels = ['muito-urgente', 'urgente', 'moderado', 'baixo']
        for level in urgency_levels:
            urgency_stats[level] = db.query(ContactSubmission).filter(ContactSubmission.urgency_level == level).count()

        # Count by notification preference
        notification_stats = {}
        notification_prefs = ['email', 'whatsapp', 'ambos']
        for pref in notification_prefs:
            notification_stats[pref] = db.query(ContactSubmission).filter(ContactSubmission.notification_preference == pref).count()

        return ContactStats(
            total_submissions=total_submissions,
            respondent_type={
                'idoso': idoso_count,
                'familiar': familiar_count
            },
            service_interest={
                'sim': interested_count,
                'talvez': maybe_count,
                'nao': not_interested_count
            },
            preferred_access={
                'presencial': presencial_count,
                'online': online_count,
                'indiferente': indiferente_count
            },
            urgency_level=urgency_stats,
            notification_preference=notification_stats
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao gerar estatísticas: {str(e)}")

# Startup event to create tables
@app.on_event("startup")
async def startup_event():
    create_tables()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
