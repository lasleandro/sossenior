from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
import json
from ..database import Base

class ContactSubmission(Base):
    __tablename__ = 'contact_submissions'

    id = Column(Integer, primary_key=True, index=True)
    respondent_type = Column(String(20), nullable=False)  # 'idoso' or 'familiar'
    age_range = Column(String(20), nullable=False)
    income_range = Column(String(30), nullable=False)
    difficult_tasks = Column(Text)  # JSON string of selected tasks
    other_task = Column(Text)
    would_use_service = Column(String(10), nullable=False)  # 'sim', 'talvez', 'nao'
    preferred_access = Column(String(20), nullable=False)  # 'presencial', 'online', 'indiferente'
    email = Column(String(120), nullable=False)
    whatsapp = Column(String(20))  # Optional
    notification_preference = Column(String(20))  # 'email', 'whatsapp', 'ambos'
    additional_suggestions = Column(Text)
    urgency_level = Column(String(20))  # 'muito-urgente', 'urgente', 'moderado', 'baixo'
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f'<ContactSubmission {self.email} - {self.created_at}>'

    def to_dict(self):
        return {
            'id': self.id,
            'respondent_type': self.respondent_type,
            'age_range': self.age_range,
            'income_range': self.income_range,
            'difficult_tasks': json.loads(self.difficult_tasks) if self.difficult_tasks else [],
            'other_task': self.other_task,
            'would_use_service': self.would_use_service,
            'preferred_access': self.preferred_access,
            'email': self.email,
            'whatsapp': self.whatsapp,
            'notification_preference': self.notification_preference,
            'additional_suggestions': self.additional_suggestions,
            'urgency_level': self.urgency_level,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def set_difficult_tasks(self, tasks_list):
        """Convert list of tasks to JSON string for storage"""
        self.difficult_tasks = json.dumps(tasks_list) if tasks_list else None

    def get_difficult_tasks(self):
        """Get list of tasks from JSON string"""
        return json.loads(self.difficult_tasks) if self.difficult_tasks else []

