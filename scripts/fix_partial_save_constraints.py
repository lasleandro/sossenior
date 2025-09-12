#!/usr/bin/env python3
"""
Migration script to fix NOT NULL constraints for partial save functionality.

This script removes NOT NULL constraints from fields that should be optional
for partial form saves, allowing the auto-save feature to work properly.
"""

import sqlite3
import shutil
from datetime import datetime
import os

def backup_database():
    """Create a backup of the current database"""
    db_path = 'src/database/app.db'
    backup_path = f'src/database/app.db.backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}'
    
    if os.path.exists(db_path):
        shutil.copy2(db_path, backup_path)
        print(f"Database backed up to: {backup_path}")
        return backup_path
    else:
        print("No existing database found - will create new one")
        return None

def migrate_contact_submissions_table():
    """Migrate the contact_submissions table to allow NULL values for partial saves"""
    
    # Backup database first
    backup_path = backup_database()
    
    # Connect to database
    conn = sqlite3.connect('src/database/app.db')
    cursor = conn.cursor()
    
    try:
        print("Starting migration of contact_submissions table...")
        
        # SQLite doesn't support DROP COLUMN or ALTER COLUMN directly
        # We need to recreate the table with the new schema
        
        # 1. Create new table with correct schema (allowing NULLs)
        cursor.execute('''
        CREATE TABLE contact_submissions_new (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            
            -- Basic Demographics (now nullable for partial saves)
            respondent_type VARCHAR(20),
            age_range VARCHAR(20),
            income_range VARCHAR(30),
            
            -- Difficult Tasks
            difficult_tasks TEXT,
            other_task TEXT,
            
            -- Service Interest (now nullable)
            would_use_service VARCHAR(10),
            
            -- Access Preferences (now nullable)
            preferred_access VARCHAR(20),
            
            -- Contact (email now nullable for partial saves)
            email VARCHAR(120),
            whatsapp VARCHAR(20),
            notification_preference VARCHAR(20),
            additional_suggestions TEXT,
            urgency_level VARCHAR(20),
            
            -- System timestamps
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            
            -- System fields
            is_complete BOOLEAN DEFAULT 0,
            session_id VARCHAR(100),
            current_step INTEGER DEFAULT 1,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            
            -- Priority Rankings
            priority_emprestimos TEXT,
            priority_gov_inss TEXT,
            priority_documentos TEXT,
            priority_viagens TEXT,
            priority_digitais TEXT,
            priority_pagamentos TEXT,
            priority_outros TEXT,
            priority_outros_desc TEXT,
            
            -- Service Priorities
            service_priority_atendimento TEXT,
            service_priority_seguranca TEXT,
            service_priority_espaco TEXT,
            service_priority_relatorio TEXT,
            service_priority_online TEXT,
            service_priority_presencial TEXT,
            service_priority_outros TEXT,
            service_priority_outros_desc TEXT,
            
            -- Access Preferences continued
            travel_time TEXT,
            session_duration TEXT,
            online_experience TEXT,
            
            -- Pricing
            single_service_price TEXT,
            monthly_plan_interest TEXT,
            package1_price TEXT,
            package2_price TEXT,
            package3_price TEXT
        )
        ''')
        
        # 2. Copy existing data from old table (if it exists)
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='contact_submissions'")
        if cursor.fetchone():
            print("Copying existing data...")
            cursor.execute('''
            INSERT INTO contact_submissions_new 
            SELECT * FROM contact_submissions
            ''')
            
            # 3. Drop old table
            cursor.execute('DROP TABLE contact_submissions')
        
        # 4. Rename new table
        cursor.execute('ALTER TABLE contact_submissions_new RENAME TO contact_submissions')
        
        # 5. Create indexes for performance
        cursor.execute('CREATE INDEX idx_contact_submissions_session_id ON contact_submissions(session_id)')
        cursor.execute('CREATE INDEX idx_contact_submissions_created_at ON contact_submissions(created_at)')
        cursor.execute('CREATE INDEX idx_contact_submissions_is_complete ON contact_submissions(is_complete)')
        
        # Commit changes
        conn.commit()
        print("Migration completed successfully!")
        
        # Verify the new schema
        cursor.execute('PRAGMA table_info(contact_submissions)')
        columns = cursor.fetchall()
        print("\nNew table schema:")
        for col in columns:
            print(f'  {col[1]}: {col[2]} (NOT NULL: {col[3]})')
            
    except Exception as e:
        print(f"Migration failed: {e}")
        conn.rollback()
        
        # Restore backup if migration failed and backup exists
        if backup_path and os.path.exists(backup_path):
            conn.close()
            shutil.copy2(backup_path, 'src/database/app.db')
            print(f"Database restored from backup: {backup_path}")
        
        raise e
        
    finally:
        conn.close()

if __name__ == "__main__":
    print("SOS Senior Database Migration")
    print("=============================")
    print("This will update the contact_submissions table to support partial saves.")
    print()
    
    # Change to the correct directory
    if not os.path.exists('src/database'):
        os.makedirs('src/database', exist_ok=True)
    
    try:
        migrate_contact_submissions_table()
        print("\n✅ Migration completed successfully!")
        print("The partial save functionality should now work properly.")
        
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        print("Please check the error and try again.")
