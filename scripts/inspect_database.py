#!/usr/bin/env python3
"""
Database inspection script for SOS Senior
Shows all tables and their data with proper formatting
"""

import sqlite3
import os
from pathlib import Path
from datetime import datetime
import json

def format_json_field(value):
    """Format JSON fields for better readability"""
    if value:
        try:
            parsed = json.loads(value)
            return json.dumps(parsed, ensure_ascii=False, indent=2)
        except:
            return value
    return value

def truncate_text(text, max_length=50):
    """Truncate long text fields for table display"""
    if text and len(str(text)) > max_length:
        return str(text)[:max_length] + "..."
    return text

def inspect_database():
    """Inspect the SOS Senior database"""
    
    # Get the database path
    db_path = Path(__file__).parent / "src" / "database" / "app.db"
    
    if not db_path.exists():
        print("❌ Database file not found!")
        print(f"Expected location: {db_path}")
        print("Run the application first to create the database.")
        return
    
    print("🔍 SOS Senior Database Inspector")
    print("=" * 60)
    print(f"Database: {db_path}")
    print(f"Size: {os.path.getsize(db_path)} bytes")
    print(f"Last modified: {datetime.fromtimestamp(os.path.getmtime(db_path))}")
    print()
    
    try:
        conn = sqlite3.connect(str(db_path))
        conn.row_factory = sqlite3.Row  # This allows us to access columns by name
        cursor = conn.cursor()
        
        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        tables = cursor.fetchall()
        
        if not tables:
            print("📋 No tables found in the database")
            return
        
        print(f"📋 Found {len(tables)} table(s):")
        for table in tables:
            print(f"   • {table['name']}")
        print()
        
        # Inspect each table
        for table in tables:
            table_name = table['name']
            print(f"📊 Table: {table_name}")
            print("-" * 40)
            
            # Get table schema
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            print("🏗️  Schema:")
            for col in columns:
                nullable = "NULL" if col['notnull'] == 0 else "NOT NULL"
                default = f" DEFAULT {col['dflt_value']}" if col['dflt_value'] else ""
                pk = " PRIMARY KEY" if col['pk'] else ""
                print(f"   {col['name']: <20} {col['type']: <15} {nullable}{default}{pk}")
            
            # Get row count
            cursor.execute(f"SELECT COUNT(*) as count FROM {table_name}")
            row_count = cursor.fetchone()['count']
            print(f"\n📈 Total records: {row_count}")
            
            if row_count > 0:
                # Show sample data
                limit = min(row_count, 10)  # Show max 10 records
                cursor.execute(f"SELECT * FROM {table_name} ORDER BY rowid DESC LIMIT {limit}")
                rows = cursor.fetchall()
                
                print(f"\n🔍 Sample data (showing {len(rows)} most recent records):")
                print()
                
                if table_name == 'contact_submissions':
                    # Special formatting for contact submissions
                    for i, row in enumerate(rows, 1):
                        print(f"Record #{i}:")
                        print(f"  ID: {row['id']}")
                        print(f"  Type: {row['respondent_type'] or 'N/A'}")
                        print(f"  Age: {row['age_range'] or 'N/A'}")
                        print(f"  Income: {row['income_range'] or 'N/A'}")
                        print(f"  Email: {row['email'] or 'N/A'}")
                        print(f"  WhatsApp: {row['whatsapp'] or 'N/A'}")
                        print(f"  Would use service: {row['would_use_service'] or 'N/A'}")
                        print(f"  Preferred access: {row['preferred_access'] or 'N/A'}")
                        print(f"  Urgency: {row['urgency_level'] or 'N/A'}")
                        
                        # Handle difficult_tasks JSON
                        if row['difficult_tasks']:
                            try:
                                tasks = json.loads(row['difficult_tasks'])
                                print(f"  Difficult tasks: {', '.join(tasks)}")
                            except:
                                print(f"  Difficult tasks: {row['difficult_tasks']}")
                        else:
                            print(f"  Difficult tasks: N/A")
                        
                        print(f"  Other task: {truncate_text(row['other_task']) or 'N/A'}")
                        print(f"  Additional suggestions: {truncate_text(row['additional_suggestions']) or 'N/A'}")
                        print(f"  Notification preference: {row['notification_preference'] or 'N/A'}")
                        
                        # New auto-save fields (handle missing columns gracefully)
                        try:
                            is_complete = row['is_complete'] if 'is_complete' in row.keys() else None
                            print(f"  Is complete: {'Yes' if is_complete else 'No'}")
                        except (IndexError, KeyError):
                            print(f"  Is complete: N/A")
                        
                        try:
                            session_id = row['session_id'] if 'session_id' in row.keys() else None
                            print(f"  Session ID: {session_id or 'N/A'}")
                        except (IndexError, KeyError):
                            print(f"  Session ID: N/A")
                        
                        try:
                            current_step = row['current_step'] if 'current_step' in row.keys() else None
                            print(f"  Current step: {current_step or 'N/A'}")
                        except (IndexError, KeyError):
                            print(f"  Current step: N/A")
                        
                        print(f"  Created: {row['created_at']}")
                        
                        try:
                            updated_at = row['updated_at'] if 'updated_at' in row.keys() else None
                            print(f"  Updated: {updated_at or 'N/A'}")
                        except (IndexError, KeyError):
                            print(f"  Updated: N/A")
                        print()
                else:
                    # Generic table display
                    column_names = [description[0] for description in cursor.description]
                    
                    # Print header
                    header = " | ".join(f"{col[:15]: <15}" for col in column_names)
                    print(f"  {header}")
                    print(f"  {'-' * len(header)}")
                    
                    # Print data rows
                    for row in rows:
                        row_data = " | ".join(f"{truncate_text(str(row[col]), 15): <15}" for col in column_names)
                        print(f"  {row_data}")
            
            print("\n" + "=" * 60 + "\n")
        
        # Database statistics
        print("📊 Database Statistics:")
        print("-" * 30)
        
        if any(table['name'] == 'contact_submissions' for table in tables):
            # Check if is_complete column exists
            cursor.execute("PRAGMA table_info(contact_submissions)")
            columns = [col['name'] for col in cursor.fetchall()]
            
            if 'is_complete' in columns:
                # Complete vs Partial submissions
                cursor.execute("SELECT COUNT(*) as count FROM contact_submissions WHERE is_complete = 1")
                complete_count = cursor.fetchone()['count']
                
                cursor.execute("SELECT COUNT(*) as count FROM contact_submissions WHERE is_complete = 0 OR is_complete IS NULL")
                partial_count = cursor.fetchone()['count']
                
                print(f"Complete submissions: {complete_count}")
                print(f"Partial submissions: {partial_count}")
                print(f"Total submissions: {complete_count + partial_count}")
            else:
                # Fallback for old schema
                cursor.execute("SELECT COUNT(*) as count FROM contact_submissions")
                total_count = cursor.fetchone()['count']
                print(f"Total submissions: {total_count}")
                print("(Auto-save fields not available in this database version)")
            
            # Most common respondent type
            cursor.execute("""
                SELECT respondent_type, COUNT(*) as count 
                FROM contact_submissions 
                WHERE respondent_type IS NOT NULL
                GROUP BY respondent_type 
                ORDER BY count DESC
            """)
            respondent_stats = cursor.fetchall()
            
            if respondent_stats:
                print("\nRespondent types:")
                for stat in respondent_stats:
                    print(f"  {stat['respondent_type']}: {stat['count']}")
            
            # Most common age ranges
            cursor.execute("""
                SELECT age_range, COUNT(*) as count 
                FROM contact_submissions 
                WHERE age_range IS NOT NULL
                GROUP BY age_range 
                ORDER BY count DESC
            """)
            age_stats = cursor.fetchall()
            
            if age_stats:
                print("\nAge ranges:")
                for stat in age_stats:
                    print(f"  {stat['age_range']}: {stat['count']}")
        
    except Exception as e:
        print(f"❌ Error inspecting database: {e}")
    
    finally:
        conn.close()
        print("\n✅ Database inspection completed!")

if __name__ == "__main__":
    inspect_database()
