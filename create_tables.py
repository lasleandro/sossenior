"""Small utility to create the SQLite database and tables for the app.

Run with:

    python create_tables.py

This imports the SQLAlchemy models and calls the create_tables() helper in
`src/database.py` that uses the declarative Base to create tables.
"""
import sys
import os

# Ensure source package is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.database import create_tables

if __name__ == '__main__':
    print('Creating database tables...')
    create_tables()
    print('Done. Tables created (if they did not exist).')
