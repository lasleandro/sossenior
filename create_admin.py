#!/usr/bin/env python3
"""
Create the first admin user for SOS Senior application
Run this script to create a superuser admin account
"""

import sys
import os
import getpass

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(__file__))

from src.database import SessionLocal, create_tables
from src.models.user import AdminUser
from src.models.contact import ContactSubmission  # Import to register models

def create_admin_user():
    """Create a new admin user"""
    print("🔐 SOS Senior - Criar Usuário Administrador")
    print("=" * 50)
    
    # Create database tables
    create_tables()
    
    db = SessionLocal()
    
    try:
        # Check if any admin user already exists
        existing_admin = db.query(AdminUser).first()
        if existing_admin:
            print("⚠️  Um usuário administrador já existe!")
            print(f"   Usuário existente: {existing_admin.username}")
            response = input("Deseja criar outro usuário administrador? (s/N): ")
            if response.lower() not in ['s', 'sim', 'y', 'yes']:
                print("Operação cancelada.")
                return
        
        print("\n📝 Dados do novo administrador:")
        
        # Get username
        while True:
            username = input("Nome de usuário: ").strip()
            if not username:
                print("❌ Nome de usuário é obrigatório!")
                continue
            
            # Check if username exists
            if db.query(AdminUser).filter(AdminUser.username == username).first():
                print("❌ Nome de usuário já existe!")
                continue
            
            break
        
        # Get email
        while True:
            email = input("Email: ").strip()
            if not email or '@' not in email:
                print("❌ Email inválido!")
                continue
            
            # Check if email exists
            if db.query(AdminUser).filter(AdminUser.email == email).first():
                print("❌ Email já existe!")
                continue
            
            break
        
        # Get password
        while True:
            password = getpass.getpass("Senha (mínimo 8 caracteres): ")
            if len(password) < 8:
                print("❌ Senha deve ter pelo menos 8 caracteres!")
                continue
            
            password_confirm = getpass.getpass("Confirme a senha: ")
            if password != password_confirm:
                print("❌ Senhas não coincidem!")
                continue
            
            break
        
        # Check if this should be a superuser
        is_superuser = False
        if not existing_admin:
            print("\n👑 Este será o primeiro administrador (superusuário)")
            is_superuser = True
        else:
            response = input("Tornar este usuário um superusuário? (s/N): ")
            is_superuser = response.lower() in ['s', 'sim', 'y', 'yes']
        
        # Create the admin user
        admin_user = AdminUser(
            username=username,
            email=email,
            is_superuser=is_superuser
        )
        admin_user.set_password(password)
        
        db.add(admin_user)
        db.commit()
        
        print("\n✅ Administrador criado com sucesso!")
        print(f"   👤 Usuário: {username}")
        print(f"   📧 Email: {email}")
        print(f"   👑 Superusuário: {'Sim' if is_superuser else 'Não'}")
        print(f"\n🌐 Acesse a área administrativa em: http://localhost:8000/admin")
        
    except Exception as e:
        print(f"\n❌ Erro ao criar administrador: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin_user()
