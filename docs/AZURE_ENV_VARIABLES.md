# Azure Web App Environment Variables Configuration

## Required Environment Variables for Production

Set these environment variables in your Azure Web App Configuration:

### **Essential Production Settings:**

```
DEBUG=false
HOST=0.0.0.0
PORT=8000
SECRET_KEY=your-super-strong-secret-key-at-least-32-characters-long
JWT_SECRET_KEY=your-jwt-secret-key-at-least-32-characters-long
```

### **Database Configuration:**

**Option 1: SQLite (Simple, for small scale)**
```
DATABASE_URL=sqlite:///./database/app.db
```

**Option 2: PostgreSQL (Recommended for production)**
```
DATABASE_URL=postgresql://username:password@your-postgres-server.postgres.database.azure.com:5432/sossenior?sslmode=require
```

### **CORS Configuration:**
```
CORS_ORIGINS=https://your-app-name.azurewebsites.net,https://your-custom-domain.com
```
*Note: Use comma-separated values for multiple domains. No spaces around commas.*

### **Application Metadata (Optional - uses defaults if not set):**
```
APP_NAME=SOS Senior
APP_VERSION=1.0.0
```

---

## Optional Environment Variables (Future Features)

These are not required for current functionality but are configured for future use:

### **Email Configuration (for notifications):**
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### **WhatsApp Integration (for notifications):**
```
WHATSAPP_API_KEY=your-whatsapp-api-key
WHATSAPP_PHONE_NUMBER=your-whatsapp-phone-number
```

---

## How to Set in Azure Web App

### Via Azure Portal:
1. Go to your Web App in Azure Portal
2. Navigate to **Configuration** → **Application settings**
3. Click **+ New application setting**
4. Add each environment variable with its name and value

### Via Azure CLI:
```bash
az webapp config appsettings set --resource-group your-rg --name your-app --settings \
  DEBUG=false \
  HOST=0.0.0.0 \
  PORT=8000 \
  SECRET_KEY="your-super-strong-secret-key" \
  JWT_SECRET_KEY="your-jwt-secret-key" \
  DATABASE_URL="sqlite:///./database/app.db" \
  CORS_ORIGINS="https://your-app.azurewebsites.net"
```

## Security Notes

- **SECRET_KEY** and **JWT_SECRET_KEY**: Generate strong random keys (32+ characters)
- **DATABASE_URL**: If using PostgreSQL, ensure SSL is enabled
- **CORS_ORIGINS**: Only include your actual domain names
- Never commit actual secret values to version control
