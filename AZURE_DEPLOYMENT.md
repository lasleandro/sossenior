# Azure Web App Configuration

## Environment Variables
Set the following environment variables in Azure Web App configuration:

### Required:
- `DATABASE_URL`: `sqlite:///./database/app.db` (or PostgreSQL connection string for production)
- `HOST`: `0.0.0.0`
- `PORT`: `8000`
- `DEBUG`: `false`

### Optional:
- `SECRET_KEY`: Strong secret key for production
- `JWT_SECRET_KEY`: Strong JWT secret key
- `CORS_ORIGINS`: Comma-separated list of allowed origins

## Deployment Commands

### Using Docker (Recommended):
```bash
# Build image
docker build -t sossenior .

# Run locally to test
docker run -p 8000:8000 sossenior

# Deploy to Azure Container Registry (ACR)
az acr build --registry <your-registry> --image sossenior:latest .
```

### Using direct deployment:
```bash
# Install dependencies
pip install -r requirements.txt

# Run startup script
./startup.sh
```

## Health Check
The application includes a health check endpoint at `/health` that Azure can use to monitor the application status.

## Database
The application is configured to use SQLite by default. For production, consider using Azure Database for PostgreSQL.

## Static Files
Static files are served directly by the FastAPI application. For production, consider using Azure CDN or Azure Storage for better performance.
