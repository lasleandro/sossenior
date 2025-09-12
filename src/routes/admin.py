"""
Admin routes for authentication and data export
"""
from fastapi import APIRouter, Depends, HTTPException, status, Form, Response
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from typing import List
from datetime import datetime, timedelta
import pandas as pd
import io
import csv

from ..database import get_db
from ..auth import authenticate_user, create_access_token, get_current_user
from ..models.user import AdminUser
from ..models.contact import ContactSubmission
from ..config import settings

router = APIRouter(prefix="/admin", tags=["admin"])

# Pydantic models
class Token(BaseModel):
    access_token: str
    token_type: str

class AdminUserCreate(BaseModel):
    username: str
    email: str
    password: str

class AdminUserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool
    is_superuser: bool
    created_at: str
    last_login: str = None

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Admin login endpoint"""
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Update last login
    user.last_login = datetime.utcnow()
    db.commit()
    
    access_token_expires = timedelta(hours=settings.jwt_access_token_expire_hours)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=AdminUserResponse)
async def read_users_me(current_user: AdminUser = Depends(get_current_user)):
    """Get current user information"""
    return current_user.to_dict()

@router.get("/submissions")
async def get_all_submissions(
    current_user: AdminUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all contact submissions for admin"""
    submissions = db.query(ContactSubmission).all()
    return [submission.to_dict() for submission in submissions]

@router.get("/submissions/export/csv")
async def export_submissions_csv(
    current_user: AdminUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Export all submissions as CSV with question number prefixes"""
    submissions = db.query(ContactSubmission).all()
    
    # Convert to DataFrame using export format
    data = [submission.to_export_dict() for submission in submissions]
    df = pd.DataFrame(data)
    
    # Create CSV in memory
    output = io.StringIO()
    df.to_csv(output, index=False, encoding='utf-8')
    output.seek(0)
    
    # Create response
    response = StreamingResponse(
        io.BytesIO(output.getvalue().encode('utf-8')),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=sos_senior_survey_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"}
    )
    
    return response

@router.get("/submissions/export/excel")
async def export_submissions_excel(
    current_user: AdminUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Export all submissions as Excel with question number prefixes"""
    submissions = db.query(ContactSubmission).all()
    
    # Convert to DataFrame using export format
    data = [submission.to_export_dict() for submission in submissions]
    df = pd.DataFrame(data)
    
    # Create Excel in memory with improved formatting
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Survey_Data', index=False)
        
        # Get the worksheet to add formatting
        worksheet = writer.sheets['Survey_Data']
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)  # Cap at 50 characters
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    output.seek(0)
    
    # Create response
    response = StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=sos_senior_survey_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"}
    )
    
    return response

@router.get("/stats")
async def get_admin_stats(
    current_user: AdminUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get detailed statistics for admin"""
    
    # Total submissions
    total_complete = db.query(ContactSubmission).filter(ContactSubmission.is_complete == True).count()
    total_partial = db.query(ContactSubmission).filter(ContactSubmission.is_complete == False).count()
    
    # Recent submissions (last 7 days)
    week_ago = datetime.utcnow() - timedelta(days=7)
    recent_submissions = db.query(ContactSubmission).filter(ContactSubmission.created_at >= week_ago).count()
    
    # Submissions by respondent type
    respondent_stats = db.execute(
        text("SELECT respondent_type, COUNT(*) as count FROM contact_submissions WHERE respondent_type IS NOT NULL GROUP BY respondent_type")
    ).fetchall()
    
    # Submissions by service interest
    service_interest_stats = db.execute(
        text("SELECT would_use_service, COUNT(*) as count FROM contact_submissions WHERE would_use_service IS NOT NULL GROUP BY would_use_service")
    ).fetchall()
    
    return {
        "total_submissions": {
            "complete": total_complete,
            "partial": total_partial,
            "total": total_complete + total_partial
        },
        "recent_submissions_7_days": recent_submissions,
        "respondent_type_breakdown": {row[0]: row[1] for row in respondent_stats},
        "service_interest_breakdown": {row[0]: row[1] for row in service_interest_stats}
    }

@router.post("/create-admin")
async def create_admin_user(
    admin_data: AdminUserCreate,
    current_user: AdminUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new admin user (only superusers can do this)"""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only superusers can create admin accounts"
        )
    
    # Check if username or email already exists
    if db.query(AdminUser).filter(AdminUser.username == admin_data.username).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    
    if db.query(AdminUser).filter(AdminUser.email == admin_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new admin user
    new_admin = AdminUser(
        username=admin_data.username,
        email=admin_data.email
    )
    new_admin.set_password(admin_data.password)
    
    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)
    
    return {"message": "Admin user created successfully", "user": new_admin.to_dict()}
