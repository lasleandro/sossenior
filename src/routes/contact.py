from flask import Blueprint, request, jsonify
from src.models.contact import ContactSubmission, db
import json

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/api/contact', methods=['POST'])
def submit_contact_form():
    """Handle contact form submission"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['respondent_type', 'age_range', 'income_range', 
                          'would_use_service', 'preferred_access', 'email']
        
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'Campo obrigatório: {field}'}), 400
        
        # Validate email format (basic validation)
        email = data.get('email', '').strip()
        if '@' not in email or '.' not in email:
            return jsonify({'error': 'Formato de e-mail inválido'}), 400
        
        # Create new contact submission
        submission = ContactSubmission(
            respondent_type=data.get('respondent_type'),
            age_range=data.get('age_range'),
            income_range=data.get('income_range'),
            other_task=data.get('other_task', '').strip() or None,
            would_use_service=data.get('would_use_service'),
            preferred_access=data.get('preferred_access'),
            email=email,
            whatsapp=data.get('whatsapp', '').strip() or None,
            notification_preference=data.get('notification_preference', '').strip() or None,
            additional_suggestions=data.get('additional_suggestions', '').strip() or None,
            urgency_level=data.get('urgency_level', '').strip() or None
        )
        
        # Handle difficult_tasks (list of selected tasks)
        difficult_tasks = data.get('difficult_tasks', [])
        if difficult_tasks:
            submission.set_difficult_tasks(difficult_tasks)
        
        # Save to database
        db.session.add(submission)
        db.session.commit()
        
        return jsonify({
            'message': 'Pesquisa enviada com sucesso! Obrigado por seu interesse no SOS Sênior.',
            'id': submission.id
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro interno do servidor: {str(e)}'}), 500

@contact_bp.route('/api/contact', methods=['GET'])
def get_contact_submissions():
    """Get all contact submissions (for admin purposes)"""
    try:
        submissions = ContactSubmission.query.order_by(ContactSubmission.created_at.desc()).all()
        return jsonify([submission.to_dict() for submission in submissions]), 200
    except Exception as e:
        return jsonify({'error': f'Erro ao buscar submissões: {str(e)}'}), 500

@contact_bp.route('/api/contact/<int:submission_id>', methods=['GET'])
def get_contact_submission(submission_id):
    """Get a specific contact submission"""
    try:
        submission = ContactSubmission.query.get_or_404(submission_id)
        return jsonify(submission.to_dict()), 200
    except Exception as e:
        return jsonify({'error': f'Erro ao buscar submissão: {str(e)}'}), 500

@contact_bp.route('/api/contact/stats', methods=['GET'])
def get_contact_stats():
    """Get basic statistics about contact submissions"""
    try:
        total_submissions = ContactSubmission.query.count()
        
        # Count by respondent type
        idoso_count = ContactSubmission.query.filter_by(respondent_type='idoso').count()
        familiar_count = ContactSubmission.query.filter_by(respondent_type='familiar').count()
        
        # Count by service interest
        interested_count = ContactSubmission.query.filter_by(would_use_service='sim').count()
        maybe_count = ContactSubmission.query.filter_by(would_use_service='talvez').count()
        not_interested_count = ContactSubmission.query.filter_by(would_use_service='nao').count()
        
        # Count by preferred access
        presencial_count = ContactSubmission.query.filter_by(preferred_access='presencial').count()
        online_count = ContactSubmission.query.filter_by(preferred_access='online').count()
        indiferente_count = ContactSubmission.query.filter_by(preferred_access='indiferente').count()
        
        # Count by urgency level
        urgency_stats = {}
        urgency_levels = ['muito-urgente', 'urgente', 'moderado', 'baixo']
        for level in urgency_levels:
            urgency_stats[level] = ContactSubmission.query.filter_by(urgency_level=level).count()
        
        # Count by notification preference
        notification_stats = {}
        notification_prefs = ['email', 'whatsapp', 'ambos']
        for pref in notification_prefs:
            notification_stats[pref] = ContactSubmission.query.filter_by(notification_preference=pref).count()
        
        return jsonify({
            'total_submissions': total_submissions,
            'respondent_type': {
                'idoso': idoso_count,
                'familiar': familiar_count
            },
            'service_interest': {
                'sim': interested_count,
                'talvez': maybe_count,
                'nao': not_interested_count
            },
            'preferred_access': {
                'presencial': presencial_count,
                'online': online_count,
                'indiferente': indiferente_count
            },
            'urgency_level': urgency_stats,
            'notification_preference': notification_stats
        }), 200
    except Exception as e:
        return jsonify({'error': f'Erro ao gerar estatísticas: {str(e)}'}), 500

