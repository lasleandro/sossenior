#!/usr/bin/env python3
"""
Database migration script to add comprehensive form fields to contact_submissions table.
This script adds all the new fields needed for the 15-question comprehensive survey.
"""

import sqlite3
import os
from datetime import datetime

# Database path
DB_PATH = "src/database/app.db"

def backup_database():
    """Create a backup of the current database"""
    if os.path.exists(DB_PATH):
        backup_path = f"{DB_PATH}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        import shutil
        shutil.copy2(DB_PATH, backup_path)
        print(f"Database backed up to: {backup_path}")
        return backup_path
    return None

def migrate_database():
    """Add new columns to the contact_submissions table"""
    
    # Create backup first
    backup_path = backup_database()
    
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        print("Starting database migration...")
        
        # List of new columns to add
        new_columns = [
            # Priority Rankings (Question 5)
            ("priority_emprestimos", "TEXT"),
            ("priority_gov_inss", "TEXT"),
            ("priority_documentos", "TEXT"),
            ("priority_viagens", "TEXT"),
            ("priority_digitais", "TEXT"),
            ("priority_pagamentos", "TEXT"),
            ("priority_outros", "TEXT"),
            ("priority_outros_desc", "TEXT"),
            
            # Service Priorities (Question 7)
            ("service_priority_atendimento", "TEXT"),
            ("service_priority_seguranca", "TEXT"),
            ("service_priority_espaco", "TEXT"),
            ("service_priority_relatorio", "TEXT"),
            ("service_priority_online", "TEXT"),
            ("service_priority_presencial", "TEXT"),
            ("service_priority_outros", "TEXT"),
            ("service_priority_outros_desc", "TEXT"),
            
            # Access Preferences (Questions 8-11)
            ("travel_time", "TEXT"),
            ("session_duration", "TEXT"),
            ("online_experience", "TEXT"),
            
            # Pricing (Questions 12-14)
            ("single_service_price", "TEXT"),
            ("monthly_plan_interest", "TEXT"),
            ("package1_price", "TEXT"),
            ("package2_price", "TEXT"),
            ("package3_price", "TEXT"),
        ]
        
        # Check which columns already exist
        cursor.execute("PRAGMA table_info(contact_submissions)")
        existing_columns = [column[1] for column in cursor.fetchall()]
        print(f"Found {len(existing_columns)} existing columns")
        
        # Add new columns
        columns_added = 0
        for column_name, column_type in new_columns:
            if column_name not in existing_columns:
                try:
                    cursor.execute(f"ALTER TABLE contact_submissions ADD COLUMN {column_name} {column_type}")
                    print(f"Added column: {column_name}")
                    columns_added += 1
                except sqlite3.Error as e:
                    print(f"Error adding column {column_name}: {e}")
            else:
                print(f"Column {column_name} already exists, skipping")
        
        # Update respondent_type column to handle new values (extend length)
        try:
            # SQLite doesn't support ALTER COLUMN, so we'll just note this
            print("Note: respondent_type column should support new values: 'cuidador', 'amigo_vizinho', 'profissional_saude', 'outros'")
        except Exception as e:
            print(f"Note about respondent_type: {e}")
        
        conn.commit()
        print(f"\nMigration completed successfully!")
        print(f"Added {columns_added} new columns to contact_submissions table")
        
        # Verify the migration
        cursor.execute("PRAGMA table_info(contact_submissions)")
        final_columns = cursor.fetchall()
        print(f"Table now has {len(final_columns)} columns total")
        
    except Exception as e:
        print(f"Migration failed: {e}")
        if backup_path and os.path.exists(backup_path):
            print(f"You can restore from backup: {backup_path}")
        raise
    finally:
        if 'conn' in locals():
            conn.close()

def verify_migration():
    """Verify that all expected columns exist"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("PRAGMA table_info(contact_submissions)")
        columns = [column[1] for column in cursor.fetchall()]
        
        expected_new_columns = [
            'priority_emprestimos', 'priority_gov_inss', 'priority_documentos',
            'priority_viagens', 'priority_digitais', 'priority_pagamentos',
            'priority_outros', 'priority_outros_desc', 'service_priority_atendimento',
            'service_priority_seguranca', 'service_priority_espaco', 'service_priority_relatorio',
            'service_priority_online', 'service_priority_presencial', 'service_priority_outros',
            'service_priority_outros_desc', 'travel_time', 'session_duration',
            'online_experience', 'single_service_price', 'monthly_plan_interest',
            'package1_price', 'package2_price', 'package3_price'
        ]
        
        missing_columns = [col for col in expected_new_columns if col not in columns]
        
        if missing_columns:
            print(f"Missing columns: {missing_columns}")
            return False
        else:
            print("All expected columns are present!")
            return True
            
    except Exception as e:
        print(f"Verification failed: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    print("SOS Senior - Comprehensive Form Database Migration")
    print("=" * 50)
    
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        print("Please make sure the database exists before running migration.")
        exit(1)
    
    try:
        migrate_database()
        print("\nVerifying migration...")
        if verify_migration():
            print("\n✅ Migration completed and verified successfully!")
        else:
            print("\n❌ Migration verification failed!")
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        exit(1)
