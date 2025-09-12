#!/usr/bin/env python3
"""
Database migration script to add auto-save functionality columns
Run this script to update the existing database schema
"""

import sqlite3
import os
from pathlib import Path

def migrate_database():
    # Get the database path
    db_path = Path(__file__).parent / "src" / "database" / "app.db"
    
    if not db_path.exists():
        print("Database file not found. Run the application first to create it.")
        return
    
    print(f"Migrating database at: {db_path}")
    
    try:
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # Check if the new columns already exist
        cursor.execute("PRAGMA table_info(contact_submissions)")
        columns = [column[1] for column in cursor.fetchall()]
        
        migrations_needed = []
        
        if 'is_complete' not in columns:
            migrations_needed.append("ALTER TABLE contact_submissions ADD COLUMN is_complete BOOLEAN DEFAULT 0")
        
        if 'session_id' not in columns:
            migrations_needed.append("ALTER TABLE contact_submissions ADD COLUMN session_id VARCHAR(100)")
        
        if 'current_step' not in columns:
            migrations_needed.append("ALTER TABLE contact_submissions ADD COLUMN current_step INTEGER DEFAULT 1")
        
        if 'updated_at' not in columns:
            migrations_needed.append("ALTER TABLE contact_submissions ADD COLUMN updated_at DATETIME")
        
        # Make existing required fields nullable for partial saves
        nullable_fields = [
            ('respondent_type', 'VARCHAR(20)'),
            ('age_range', 'VARCHAR(20)'),
            ('income_range', 'VARCHAR(30)'),
            ('would_use_service', 'VARCHAR(10)'),
            ('preferred_access', 'VARCHAR(20)'),
            ('email', 'VARCHAR(120)')
        ]
        
        if migrations_needed:
            print("Applying migrations...")
            
            for migration in migrations_needed:
                print(f"  - {migration}")
                cursor.execute(migration)
            
            # Update existing complete submissions
            cursor.execute("""
                UPDATE contact_submissions 
                SET is_complete = 1, current_step = 5 
                WHERE email IS NOT NULL AND email != ''
            """)
            
            conn.commit()
            print("✅ Database migration completed successfully!")
            
            # Show summary
            cursor.execute("SELECT COUNT(*) FROM contact_submissions WHERE is_complete = 1")
            complete_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM contact_submissions WHERE is_complete = 0")
            partial_count = cursor.fetchone()[0]
            
            print(f"📊 Summary:")
            print(f"   Complete submissions: {complete_count}")
            print(f"   Partial submissions: {partial_count}")
            
        else:
            print("✅ Database is already up to date!")
            
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        conn.rollback()
    
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
