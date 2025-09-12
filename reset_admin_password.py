#!/usr/bin/env python3
"""
Reset admin password script
"""

import sys
import os
import getpass

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(__file__))

from src.database import SessionLocal
from src.models.user import AdminUser

def reset_admin_password():
    """Reset admin user password"""
    print("🔐 SOS Senior - Reset Admin Password")
    print("=" * 40)
    
    db = SessionLocal()
    
    try:
        # Find admin user
        username = input("Enter username to reset password: ").strip()
        user = db.query(AdminUser).filter(AdminUser.username == username).first()
        
        if not user:
            print(f"❌ User '{username}' not found!")
            return
        
        print(f"✅ Found user: {user.username} ({user.email})")
        
        # Get new password
        while True:
            password = getpass.getpass("New password (minimum 8 characters): ")
            if len(password) < 8:
                print("❌ Password must be at least 8 characters!")
                continue
            
            password_confirm = getpass.getpass("Confirm new password: ")
            if password != password_confirm:
                print("❌ Passwords don't match!")
                continue
            
            break
        
        # Update password
        user.set_password(password)
        db.commit()
        
        print("✅ Password updated successfully!")
        
        # Test the new password
        if user.verify_password(password):
            print("✅ Password verification test passed!")
        else:
            print("❌ Password verification test failed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_admin_password()
