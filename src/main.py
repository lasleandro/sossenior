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
from .models.user import AdminUser
from .config import settings
from .routes.admin import router as admin_router

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="SOS Senior - Landing page and contact form API"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="src/static"), name="static")
app.mount("/assets", StaticFiles(directory="src/assets"), name="assets")

# Include admin router
app.include_router(admin_router)

# Pydantic models for request/response
class ContactSubmissionBase(BaseModel):
    # Basic Demographics
    respondent_type: str
    age_range: str
    income_range: str
    
    # Difficult Tasks
    difficult_tasks: Optional[List[str]] = []
    other_task: Optional[str] = None
    
    # Priority Rankings
    priority_emprestimos: Optional[str] = None
    priority_gov_inss: Optional[str] = None
    priority_documentos: Optional[str] = None
    priority_viagens: Optional[str] = None
    priority_digitais: Optional[str] = None
    priority_pagamentos: Optional[str] = None
    priority_outros: Optional[str] = None
    priority_outros_desc: Optional[str] = None
    
    # Service Interest
    would_use_service: str
    
    # Service Priorities
    service_priority_atendimento: Optional[str] = None
    service_priority_seguranca: Optional[str] = None
    service_priority_espaco: Optional[str] = None
    service_priority_relatorio: Optional[str] = None
    service_priority_online: Optional[str] = None
    service_priority_presencial: Optional[str] = None
    service_priority_outros: Optional[str] = None
    service_priority_outros_desc: Optional[str] = None
    
    # Access Preferences
    preferred_access: str
    travel_time: Optional[str] = None
    session_duration: Optional[str] = None
    online_experience: Optional[str] = None
    
    # Pricing
    single_service_price: Optional[str] = None
    monthly_plan_interest: Optional[str] = None
    package1_price: Optional[str] = None
    package2_price: Optional[str] = None
    package3_price: Optional[str] = None
    
    # Contact & Final
    email: EmailStr
    whatsapp: Optional[str] = None
    notification_preference: Optional[str] = None
    additional_suggestions: Optional[str] = None

class PartialContactSubmission(BaseModel):
    # Basic Demographics
    respondent_type: Optional[str] = None
    age_range: Optional[str] = None
    income_range: Optional[str] = None
    
    # Difficult Tasks
    difficult_tasks: Optional[List[str]] = []
    other_task: Optional[str] = None
    
    # Priority Rankings
    priority_emprestimos: Optional[str] = None
    priority_gov_inss: Optional[str] = None
    priority_documentos: Optional[str] = None
    priority_viagens: Optional[str] = None
    priority_digitais: Optional[str] = None
    priority_pagamentos: Optional[str] = None
    priority_outros: Optional[str] = None
    priority_outros_desc: Optional[str] = None
    
    # Service Interest
    would_use_service: Optional[str] = None
    
    # Service Priorities
    service_priority_atendimento: Optional[str] = None
    service_priority_seguranca: Optional[str] = None
    service_priority_espaco: Optional[str] = None
    service_priority_relatorio: Optional[str] = None
    service_priority_online: Optional[str] = None
    service_priority_presencial: Optional[str] = None
    service_priority_outros: Optional[str] = None
    service_priority_outros_desc: Optional[str] = None
    
    # Access Preferences
    preferred_access: Optional[str] = None
    travel_time: Optional[str] = None
    session_duration: Optional[str] = None
    online_experience: Optional[str] = None
    
    # Pricing
    single_service_price: Optional[str] = None
    monthly_plan_interest: Optional[str] = None
    package1_price: Optional[str] = None
    package2_price: Optional[str] = None
    package3_price: Optional[str] = None
    
    # Contact & Final
    email: Optional[str] = None
    whatsapp: Optional[str] = None
    notification_preference: Optional[str] = None
    additional_suggestions: Optional[str] = None
    
    # System fields
    session_id: Optional[str] = None
    current_step: Optional[int] = 1

class ContactSubmissionResponse(BaseModel):
    id: int
    # Basic Demographics
    respondent_type: str
    age_range: str
    income_range: str
    # Difficult Tasks
    difficult_tasks: List[str]
    other_task: Optional[str]
    # Priority Rankings
    priority_emprestimos: Optional[str]
    priority_gov_inss: Optional[str]
    priority_documentos: Optional[str]
    priority_viagens: Optional[str]
    priority_digitais: Optional[str]
    priority_pagamentos: Optional[str]
    priority_outros: Optional[str]
    priority_outros_desc: Optional[str]
    # Service Interest
    would_use_service: str
    # Service Priorities
    service_priority_atendimento: Optional[str]
    service_priority_seguranca: Optional[str]
    service_priority_espaco: Optional[str]
    service_priority_relatorio: Optional[str]
    service_priority_online: Optional[str]
    service_priority_presencial: Optional[str]
    service_priority_outros: Optional[str]
    service_priority_outros_desc: Optional[str]
    # Access Preferences
    preferred_access: str
    travel_time: Optional[str]
    session_duration: Optional[str]
    online_experience: Optional[str]
    # Pricing
    single_service_price: Optional[str]
    monthly_plan_interest: Optional[str]
    package1_price: Optional[str]
    package2_price: Optional[str]
    package3_price: Optional[str]
    # Contact & Final
    email: str
    whatsapp: Optional[str]
    notification_preference: Optional[str]
    additional_suggestions: Optional[str]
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

@app.get("/health")
async def health_check():
    """Health check endpoint for Azure Web App"""
    return {"status": "healthy", "app": settings.app_name, "version": settings.app_version}

@app.get("/admin")
async def admin_page():
    """Serve the admin page"""
    return FileResponse("src/static/admin.html")

@app.post("/api/contact", response_model=dict)
async def submit_contact_form(
    submission: ContactSubmissionBase,
    db: Session = Depends(get_db)
):
    """Handle complete contact form submission"""
    try:
        # Create new contact submission
        db_submission = ContactSubmission(
            # Basic Demographics
            respondent_type=submission.respondent_type,
            age_range=submission.age_range,
            income_range=submission.income_range,
            # Difficult Tasks
            difficult_tasks=json.dumps(submission.difficult_tasks) if submission.difficult_tasks else None,
            other_task=submission.other_task,
            # Priority Rankings
            priority_emprestimos=submission.priority_emprestimos,
            priority_gov_inss=submission.priority_gov_inss,
            priority_documentos=submission.priority_documentos,
            priority_viagens=submission.priority_viagens,
            priority_digitais=submission.priority_digitais,
            priority_pagamentos=submission.priority_pagamentos,
            priority_outros=submission.priority_outros,
            priority_outros_desc=submission.priority_outros_desc,
            # Service Interest
            would_use_service=submission.would_use_service,
            # Service Priorities
            service_priority_atendimento=submission.service_priority_atendimento,
            service_priority_seguranca=submission.service_priority_seguranca,
            service_priority_espaco=submission.service_priority_espaco,
            service_priority_relatorio=submission.service_priority_relatorio,
            service_priority_online=submission.service_priority_online,
            service_priority_presencial=submission.service_priority_presencial,
            service_priority_outros=submission.service_priority_outros,
            service_priority_outros_desc=submission.service_priority_outros_desc,
            # Access Preferences
            preferred_access=submission.preferred_access,
            travel_time=submission.travel_time,
            session_duration=submission.session_duration,
            online_experience=submission.online_experience,
            # Pricing
            single_service_price=submission.single_service_price,
            monthly_plan_interest=submission.monthly_plan_interest,
            package1_price=submission.package1_price,
            package2_price=submission.package2_price,
            package3_price=submission.package3_price,
            # Contact & Final
            email=submission.email,
            whatsapp=submission.whatsapp,
            notification_preference=submission.notification_preference,
            additional_suggestions=submission.additional_suggestions,
            # System fields
            is_complete=True,
            current_step=8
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

@app.post("/api/contact/partial", response_model=dict)
async def save_partial_contact_form(
    submission: PartialContactSubmission,
    db: Session = Depends(get_db)
):
    """Handle partial contact form saves (auto-save functionality)"""
    try:
        session_id = submission.session_id
        if not session_id:
            raise HTTPException(status_code=400, detail="session_id é obrigatório para salvamento parcial")
        
        # Check if we already have a partial submission for this session
        existing_submission = db.query(ContactSubmission).filter(
            ContactSubmission.session_id == session_id,
            ContactSubmission.is_complete == False
        ).first()
        
        if existing_submission:
            # Update existing partial submission
            for field, value in submission.dict(exclude_unset=True).items():
                if field == 'difficult_tasks' and value:
                    existing_submission.difficult_tasks = json.dumps(value)
                elif field != 'session_id':  # Don't update session_id
                    setattr(existing_submission, field, value)
            
            db.commit()
            db.refresh(existing_submission)
            
            return {
                "message": "Progresso salvo automaticamente",
                "id": existing_submission.id,
                "session_id": session_id
            }
        else:
            # Create new partial submission
            db_submission = ContactSubmission(
                # Basic Demographics
                respondent_type=submission.respondent_type,
                age_range=submission.age_range,
                income_range=submission.income_range,
                # Difficult Tasks
                difficult_tasks=json.dumps(submission.difficult_tasks) if submission.difficult_tasks else None,
                other_task=submission.other_task,
                # Priority Rankings
                priority_emprestimos=submission.priority_emprestimos,
                priority_gov_inss=submission.priority_gov_inss,
                priority_documentos=submission.priority_documentos,
                priority_viagens=submission.priority_viagens,
                priority_digitais=submission.priority_digitais,
                priority_pagamentos=submission.priority_pagamentos,
                priority_outros=submission.priority_outros,
                priority_outros_desc=submission.priority_outros_desc,
                # Service Interest
                would_use_service=submission.would_use_service,
                # Service Priorities
                service_priority_atendimento=submission.service_priority_atendimento,
                service_priority_seguranca=submission.service_priority_seguranca,
                service_priority_espaco=submission.service_priority_espaco,
                service_priority_relatorio=submission.service_priority_relatorio,
                service_priority_online=submission.service_priority_online,
                service_priority_presencial=submission.service_priority_presencial,
                service_priority_outros=submission.service_priority_outros,
                service_priority_outros_desc=submission.service_priority_outros_desc,
                # Access Preferences
                preferred_access=submission.preferred_access,
                travel_time=submission.travel_time,
                session_duration=submission.session_duration,
                online_experience=submission.online_experience,
                # Pricing
                single_service_price=submission.single_service_price,
                monthly_plan_interest=submission.monthly_plan_interest,
                package1_price=submission.package1_price,
                package2_price=submission.package2_price,
                package3_price=submission.package3_price,
                # Contact & Final
                email=submission.email,
                whatsapp=submission.whatsapp,
                notification_preference=submission.notification_preference,
                additional_suggestions=submission.additional_suggestions,
                # System fields
                session_id=session_id,
                current_step=submission.current_step or 1,
                is_complete=False
            )

            db.add(db_submission)
            db.commit()
            db.refresh(db_submission)

            return {
                "message": "Progresso salvo automaticamente",
                "id": db_submission.id,
                "session_id": session_id
            }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao salvar progresso: {str(e)}")

@app.get("/api/contact/partial/{session_id}", response_model=dict)
async def get_partial_contact_form(
    session_id: str,
    db: Session = Depends(get_db)
):
    """Retrieve partial contact form data for a session"""
    try:
        submission = db.query(ContactSubmission).filter(
            ContactSubmission.session_id == session_id,
            ContactSubmission.is_complete == False
        ).first()
        
        if not submission:
            return {"found": False, "data": None}
        
        return {
            "found": True,
            "data": submission.to_dict()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao recuperar dados: {str(e)}")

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
