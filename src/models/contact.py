from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.sql import func
import json
from ..database import Base

class ContactSubmission(Base):
    __tablename__ = 'contact_submissions'

    id = Column(Integer, primary_key=True, index=True)
    
    # Basic Demographics
    respondent_type = Column(String(30))  # 'idoso', 'familiar', 'cuidador', 'amigo_vizinho', 'profissional_saude', 'outros'
    age_range = Column(String(20))
    income_range = Column(String(30))
    
    # Difficult Tasks (Question 4)
    difficult_tasks = Column(Text)  # JSON string of selected tasks
    other_task = Column(Text)
    
    # Priority Rankings (Question 5)
    priority_emprestimos = Column(String(10))
    priority_gov_inss = Column(String(10))
    priority_documentos = Column(String(10))
    priority_viagens = Column(String(10))
    priority_digitais = Column(String(10))
    priority_pagamentos = Column(String(10))
    priority_outros = Column(String(10))
    priority_outros_desc = Column(Text)
    
    # Service Interest (Question 6)
    would_use_service = Column(String(10))  # 'sim', 'talvez', 'nao'
    
    # Service Priorities (Question 7)
    service_priority_atendimento = Column(String(10))
    service_priority_seguranca = Column(String(10))
    service_priority_espaco = Column(String(10))
    service_priority_relatorio = Column(String(10))
    service_priority_online = Column(String(10))
    service_priority_presencial = Column(String(10))
    service_priority_outros = Column(String(10))
    service_priority_outros_desc = Column(Text)
    
    # Access Preferences (Questions 8-11)
    preferred_access = Column(String(20))  # 'presencial', 'online', 'indiferente'
    travel_time = Column(String(20))  # 'ate-15min', 'ate-30min', 'ate-1h', 'mais-1h'
    session_duration = Column(String(20))  # 'ate-30min', '30min-1h', '1h-1h30', 'mais-1h30'
    online_experience = Column(String(30))  # 'sim-frequentemente', 'sim-as-vezes', 'nao'
    
    # Pricing (Questions 12-14)
    single_service_price = Column(String(20))  # 'ate-100', '101-130', '131-160', '161-200', 'acima-200'
    monthly_plan_interest = Column(String(10))  # 'sim', 'talvez', 'nao'
    package1_price = Column(String(20))  # 'ate-200', '201-240', '241-300', 'acima-300'
    package2_price = Column(String(20))  # 'ate-300', '301-400', '401-500', 'acima-500'
    package3_price = Column(String(20))  # 'ate-450', '451-540', '541-650', 'acima-650'
    
    # Final Questions (Question 15) & Contact
    additional_suggestions = Column(Text)
    email = Column(String(120))  # now optional for partial saves
    whatsapp = Column(String(20))  # Optional
    notification_preference = Column(String(20))  # 'email', 'whatsapp', 'ambos'
    
    # System fields
    is_complete = Column(Boolean, default=False)  # Track if submission is complete
    session_id = Column(String(100))  # Track browser sessions for partial saves
    current_step = Column(Integer, default=1)  # Track which step user was on
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f'<ContactSubmission {self.email} - {self.created_at}>'

    def to_dict(self):
        return {
            'id': self.id,
            # Basic Demographics
            'respondent_type': self.respondent_type,
            'age_range': self.age_range,
            'income_range': self.income_range,
            # Difficult Tasks
            'difficult_tasks': json.loads(self.difficult_tasks) if self.difficult_tasks else [],
            'other_task': self.other_task,
            # Priority Rankings
            'priority_emprestimos': self.priority_emprestimos,
            'priority_gov_inss': self.priority_gov_inss,
            'priority_documentos': self.priority_documentos,
            'priority_viagens': self.priority_viagens,
            'priority_digitais': self.priority_digitais,
            'priority_pagamentos': self.priority_pagamentos,
            'priority_outros': self.priority_outros,
            'priority_outros_desc': self.priority_outros_desc,
            # Service Interest
            'would_use_service': self.would_use_service,
            # Service Priorities
            'service_priority_atendimento': self.service_priority_atendimento,
            'service_priority_seguranca': self.service_priority_seguranca,
            'service_priority_espaco': self.service_priority_espaco,
            'service_priority_relatorio': self.service_priority_relatorio,
            'service_priority_online': self.service_priority_online,
            'service_priority_presencial': self.service_priority_presencial,
            'service_priority_outros': self.service_priority_outros,
            'service_priority_outros_desc': self.service_priority_outros_desc,
            # Access Preferences
            'preferred_access': self.preferred_access,
            'travel_time': self.travel_time,
            'session_duration': self.session_duration,
            'online_experience': self.online_experience,
            # Pricing
            'single_service_price': self.single_service_price,
            'monthly_plan_interest': self.monthly_plan_interest,
            'package1_price': self.package1_price,
            'package2_price': self.package2_price,
            'package3_price': self.package3_price,
            # Contact & Final
            'additional_suggestions': self.additional_suggestions,
            'email': self.email,
            'whatsapp': self.whatsapp,
            'notification_preference': self.notification_preference,
            # System fields
            'is_complete': self.is_complete,
            'session_id': self.session_id,
            'current_step': self.current_step,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

    def to_export_dict(self):
        """Export dictionary with question number prefixes for easy analysis"""
        return {
            # System identification
            'ID': self.id,
            'Session_ID': self.session_id,
            'Complete': 'Sim' if self.is_complete else 'Não',
            'Current_Step': self.current_step,
            'Created_At': self.created_at.isoformat() if self.created_at else None,
            'Updated_At': self.updated_at.isoformat() if self.updated_at else None,
            
            # Q1-Q3: Basic Demographics
            'Q1_Respondent_Type': self.respondent_type,
            'Q2_Age_Range': self.age_range,
            'Q3_Income_Range': self.income_range,
            
            # Q4: Difficult Tasks
            'Q4_Difficult_Tasks': ', '.join(json.loads(self.difficult_tasks)) if self.difficult_tasks else '',
            'Q4_Other_Task': self.other_task,
            
            # Q5: Priority Rankings
            'Q5_Priority_Emprestimos': self.priority_emprestimos,
            'Q5_Priority_Gov_INSS': self.priority_gov_inss,
            'Q5_Priority_Documentos': self.priority_documentos,
            'Q5_Priority_Viagens': self.priority_viagens,
            'Q5_Priority_Digitais': self.priority_digitais,
            'Q5_Priority_Pagamentos': self.priority_pagamentos,
            'Q5_Priority_Outros': self.priority_outros,
            'Q5_Priority_Outros_Desc': self.priority_outros_desc,
            
            # Q6: Service Interest
            'Q6_Would_Use_Service': self.would_use_service,
            
            # Q7: Service Priorities
            'Q7_Service_Priority_Atendimento': self.service_priority_atendimento,
            'Q7_Service_Priority_Seguranca': self.service_priority_seguranca,
            'Q7_Service_Priority_Espaco': self.service_priority_espaco,
            'Q7_Service_Priority_Relatorio': self.service_priority_relatorio,
            'Q7_Service_Priority_Online': self.service_priority_online,
            'Q7_Service_Priority_Presencial': self.service_priority_presencial,
            'Q7_Service_Priority_Outros': self.service_priority_outros,
            'Q7_Service_Priority_Outros_Desc': self.service_priority_outros_desc,
            
            # Q8-Q11: Access Preferences
            'Q8_Preferred_Access': self.preferred_access,
            'Q9_Travel_Time': self.travel_time,
            'Q10_Session_Duration': self.session_duration,
            'Q11_Online_Experience': self.online_experience,
            
            # Q12-Q14: Pricing
            'Q12_Single_Service_Price': self.single_service_price,
            'Q13_Monthly_Plan_Interest': self.monthly_plan_interest,
            'Q14A_Package1_Price': self.package1_price,
            'Q14B_Package2_Price': self.package2_price,
            'Q14C_Package3_Price': self.package3_price,
            
            # Q15 & Contact: Final Questions
            'Q15_Additional_Suggestions': self.additional_suggestions,
            'Contact_Email': self.email,
            'Contact_WhatsApp': self.whatsapp,
            'Contact_Notification_Preference': self.notification_preference,
        }

    def set_difficult_tasks(self, tasks_list):
        """Convert list of tasks to JSON string for storage"""
        self.difficult_tasks = json.dumps(tasks_list) if tasks_list else None

    def get_difficult_tasks(self):
        """Get list of tasks from JSON string"""
        return json.loads(self.difficult_tasks) if self.difficult_tasks else []

