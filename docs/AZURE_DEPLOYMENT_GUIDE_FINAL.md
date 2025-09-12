# 🚀 Azure Web App Deployment Guide - Final Version

## 📋 **Pre-Deployment Checklist**

### ✅ **1. Environment Configuration**
- [x] Environment variables cleaned and centralized
- [x] Only required variables in `.env`
- [x] JWT configuration made configurable
- [x] All modules load successfully
- [x] Configuration tested and verified

### ✅ **2. Application Features**
- [x] FastAPI application with async support
- [x] SQLite database with SQLAlchemy ORM
- [x] Survey form with 39 questions + metadata
- [x] Admin authentication system with JWT
- [x] Data export (CSV/Excel) with question mapping
- [x] Multiple admin user support
- [x] Responsive admin interface
- [x] Health check endpoints
- [x] CORS configuration
- [x] Docker containerization

### ✅ **3. Files Ready**
- [x] `Dockerfile` - Production container
- [x] `requirements.txt` - All dependencies
- [x] `.dockerignore` - Optimized build
- [x] `startup.sh` - Container startup script
- [x] Admin system fully implemented
- [x] Environment variables documented

---

## 🔧 **Azure App Service Configuration**

### **1. Create Azure Web App**
```bash
# Create resource group
az group create --name sos-senior-rg --location "East US"

# Create App Service plan
az appservice plan create --name sos-senior-plan --resource-group sos-senior-rg --sku B1 --is-linux

# Create Web App
az webapp create --resource-group sos-senior-rg --plan sos-senior-plan --name sos-senior-app --deployment-container-image-name python:3.11-slim
```

### **2. Environment Variables for Azure**

Set these in Azure Portal → App Service → Configuration → Application settings:

```bash
# Application Configuration
APP_NAME="SOS Senior"
APP_VERSION="1.0.0"
DEBUG="False"

# Server Configuration
HOST="0.0.0.0"
PORT="8000"

# Database Configuration
DATABASE_URL="sqlite:///./src/database/app.db"

# Security Configuration (⚠️ IMPORTANT: Generate new key!)
JWT_SECRET_KEY="your-strong-jwt-secret-key-here"

# JWT Token Configuration
JWT_ACCESS_TOKEN_EXPIRE_HOURS="24"

# Admin Configuration
ADMIN_ITEMS_PER_PAGE="50"

# CORS Configuration (Update with your domain)
CORS_ORIGINS=["https://your-domain.azurewebsites.net"]
```

### **3. Generate Strong JWT Secret**
```bash
# In your local environment
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## 📦 **Docker Deployment**

### **Option A: Azure Container Registry**
```bash
# Build and push to ACR
az acr create --resource-group sos-senior-rg --name sossenioracr --sku Basic
az acr build --registry sossenioracr --image sos-senior:latest .

# Configure Web App to use ACR
az webapp config container set --name sos-senior-app --resource-group sos-senior-rg --docker-custom-image-name sossenioracr.azurecr.io/sos-senior:latest
```

### **Option B: GitHub Actions (Recommended)**
Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Azure Web App

on:
  push:
    branches: [ main ]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v1
    
    - name: Log in to Azure Container Registry
      uses: azure/docker-login@v1
      with:
        login-server: ${{ secrets.REGISTRY_LOGIN_SERVER }}
        username: ${{ secrets.REGISTRY_USERNAME }}
        password: ${{ secrets.REGISTRY_PASSWORD }}
    
    - name: Build and push container image to registry
      uses: docker/build-push-action@v2
      with:
        push: true
        tags: ${{ secrets.REGISTRY_LOGIN_SERVER }}/sos-senior:${{ github.sha }}
        file: ./Dockerfile
    
    - name: Deploy to Azure Web App
      uses: azure/webapps-deploy@v2
      with:
        app-name: 'sos-senior-app'
        publish-profile: ${{ secrets.AZURE_WEBAPP_PUBLISH_PROFILE }}
        images: '${{ secrets.REGISTRY_LOGIN_SERVER }}/sos-senior:${{ github.sha }}'
```

---

## 🔐 **Security Configuration**

### **1. Admin User Setup**
After deployment, create your first admin user:

```bash
# SSH into Azure Web App container
az webapp ssh --resource-group sos-senior-rg --name sos-senior-app

# Create admin user
python -c "
from src.models.user import AdminUser
from src.database import get_db
import asyncio

async def create_admin():
    async with get_db() as db:
        admin = AdminUser(
            username='admin',
            email='admin@example.com'
        )
        admin.set_password('your-secure-password')
        db.add(admin)
        await db.commit()
        print('Admin user created!')

asyncio.run(create_admin())
"
```

### **2. SSL/HTTPS**
- Azure Web Apps automatically provide SSL certificates
- Your app will be available at: `https://sos-senior-app.azurewebsites.net`

---

## 📊 **Admin System Features**

### **1. Admin Dashboard**
- **URL**: `https://your-app.azurewebsites.net/admin`
- **Features**:
  - 📊 Statistics dashboard
  - 📄 Data export (CSV/Excel)
  - 👥 User management
  - 📈 Response analytics

### **2. Data Export Features**
- **CSV Export**: `/admin/export/csv`
- **Excel Export**: `/admin/export/excel`
- **Question Mapping**: Columns prefixed with Q1_, Q2_, etc.
- **41 Total Columns**: 39 questions + created_at + id

### **3. API Endpoints**
```
GET  /admin/              - Admin dashboard
POST /admin/login         - Admin authentication
GET  /admin/me            - Current admin user
GET  /admin/stats         - Response statistics
GET  /admin/contacts      - All responses
GET  /admin/export/csv    - CSV download
GET  /admin/export/excel  - Excel download
POST /admin/users         - Create admin user
GET  /admin/users         - List admin users
```

---

## 🎯 **Post-Deployment Testing**

### **1. Health Checks**
```bash
# Application health
curl https://your-app.azurewebsites.net/health

# Database health
curl https://your-app.azurewebsites.net/health/db
```

### **2. Survey Form**
- Visit: `https://your-app.azurewebsites.net`
- Fill out the survey form
- Verify data is saved

### **3. Admin System**
- Visit: `https://your-app.azurewebsites.net/admin`
- Login with admin credentials
- Test data export functionality

---

## 📝 **Environment Variables Summary**

| Variable | Purpose | Example Value |
|----------|---------|---------------|
| `APP_NAME` | Application name | "SOS Senior" |
| `APP_VERSION` | App version | "1.0.0" |
| `DEBUG` | Debug mode | "False" |
| `HOST` | Server host | "0.0.0.0" |
| `PORT` | Server port | "8000" |
| `DATABASE_URL` | Database path | "sqlite:///./src/database/app.db" |
| `JWT_SECRET_KEY` | JWT signing key | "strong-secret-key" |
| `JWT_ACCESS_TOKEN_EXPIRE_HOURS` | Token expiration | "24" |
| `CORS_ORIGINS` | Allowed origins | ["https://your-domain.com"] |
| `ADMIN_ITEMS_PER_PAGE` | Pagination | "50" |

---

## 🎉 **Deployment Complete!**

Your SOS Senior application is now ready for Azure Web App deployment with:

- ✅ **Secure Admin System** with JWT authentication
- ✅ **Data Export Capabilities** with question mapping
- ✅ **Production-Ready Docker Container**
- ✅ **Clean Environment Configuration**
- ✅ **Health Monitoring**
- ✅ **Multi-Admin Support**
- ✅ **Responsive Admin Interface**

**Next Steps:**
1. Deploy to Azure using your preferred method
2. Configure environment variables in Azure
3. Create your first admin user
4. Test all functionality
5. Start collecting survey responses! 🚀
