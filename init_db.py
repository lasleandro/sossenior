#!/usr/bin/env python3
"""
Database initialization script for SOS Senior application.
Creates all required database tables including admin users and contact submissions.
"""

import sys
import os

# Add the application root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.database import create_tables
    from src.models import contact, user  # Import to register all models with SQLAlchemy
    
    print("🔧 Initializing database...")
    create_tables()
    print("✅ Database tables created successfully")
    
    # Verify tables were created
    from src.database import engine
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"📋 Created tables: {', '.join(tables)}")
    
except Exception as e:
    print(f"❌ Database initialization failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
