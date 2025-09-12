#!/bin/b# Create database tables if they don't exist
python -c "
import sys
sys.path.insert(0, '/home/site/wwwroot')
from src.database import create_tables
from src.models import contact, user  # Import to register models
try:
    create_tables()
    print('Database tables created successfully')
except Exception as e:
    print(f'Database setup: {e}')
"up script for Azure Web App
echo "Starting SOS Senior application..."

# Set environment variables for production if not set
export PYTHONPATH="${PYTHONPATH}:/home/site/wwwroot"

# Create database tables if they don't exist
python -c "
import sys
sys.path.insert(0, '/home/site/wwwroot')
from src.database import create_tables
from src.models import contact  # Import to register models
try:
    create_tables()
    print('Database tables created successfully')
except Exception as e:
    print(f'Database setup: {e}')
"

# Start the application with gunicorn for production
exec gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000 --timeout 120 --access-logfile - --error-logfile - src.main:app
