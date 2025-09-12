# 🔐 Admin Area Documentation

## Overview
The SOS Senior application now includes a secure admin area for managing and exporting survey data. The admin system uses JWT authentication with bcrypt password hashing for maximum security.

## Features

### 🔑 **Secure Authentication**
- JWT token-based authentication
- Bcrypt password hashing (industry standard)
- Session management with token expiration
- Role-based access (regular admin / superuser)

### 📊 **Dashboard**
- Real-time statistics
- Complete vs partial submissions count
- Recent submissions (last 7 days)
- Breakdown by respondent type and service interest

### 📥 **Data Export**
- **CSV Export**: Raw data with question number prefixes (Q1_, Q2_, etc.)
- **Excel Export**: Formatted spreadsheet with auto-adjusted columns
- **Question Mapping**: Clear column names linked to survey questions
- **Automatic filename**: Timestamp included for organization
- **Complete Data**: All survey fields with proper formatting

### 👥 **User Management**
- Create additional admin users (superusers only)
- View current user information
- Last login tracking

## Getting Started

### 1. **Create First Admin User**
```bash
# Activate environment
source ~/anaconda3/etc/profile.d/conda.sh && conda activate sos

# Run admin creation script
python create_admin.py
```

**Default strong password requirements:**
- Minimum 8 characters
- Mix of letters, numbers, and symbols recommended
- First user automatically becomes superuser

### 2. **Access Admin Area**
```
http://localhost:8000/admin
```

### 3. **Login Credentials**
Use the username and password created in step 1.

## API Endpoints

### **Authentication**
- `POST /admin/login` - Admin login (returns JWT token)
- `GET /admin/me` - Get current user info

### **Data Management**
- `GET /admin/submissions` - List all submissions (JSON)
- `GET /admin/submissions/export/csv` - Download CSV file
- `GET /admin/submissions/export/excel` - Download Excel file
- `GET /admin/stats` - Dashboard statistics

### **User Management**
- `POST /admin/create-admin` - Create new admin (superusers only)

## Security Features

### 🔒 **Authentication Security**
- JWT tokens with configurable expiration (24h default)
- Bcrypt password hashing with salt
- Bearer token authentication
- Automatic token validation on each request

### 🛡️ **Access Control**
- Role-based permissions (admin/superuser)
- Protected routes require authentication
- Session tracking with last login timestamps
- Active/inactive user status

### 🔐 **Password Security**
- Minimum 8 character requirement
- Password confirmation during creation
- Hashed storage (never plain text)
- Individual salt per password

## Environment Variables

Add these to your `.env` file or Azure Web App Configuration:

```env
# Required for JWT tokens
JWT_SECRET_KEY=your-strong-jwt-secret-key-here

# Already configured
SECRET_KEY=your-app-secret-key-here
```

Generate secure keys:
```bash
python generate_keys.py
```

## Production Deployment

### **Azure Web App**
1. Set environment variables in Azure Configuration
2. Deploy application (includes admin functionality)
3. Create admin user via script or API

### **Security Considerations**
- Use strong, unique JWT_SECRET_KEY in production
- Regular password updates for admin users
- Monitor admin access logs
- Use HTTPS in production (automatic in Azure)

## Usage Examples

### **Create Admin User Programmatically**
```python
from src.models.user import AdminUser
from src.database import SessionLocal

db = SessionLocal()
admin = AdminUser(username="newadmin", email="admin@company.com")
admin.set_password("SecurePassword123!")
db.add(admin)
db.commit()
```

### **Export Data via API**
```bash
# Login and get token
TOKEN=$(curl -X POST "http://localhost:8000/admin/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=yourpassword" | jq -r .access_token)

# Export CSV
curl -H "Authorization: Bearer $TOKEN" \
  "http://localhost:8000/admin/submissions/export/csv" \
  -o submissions.csv
```

## Troubleshooting

### **Common Issues**

1. **"Import errors"**
   - Ensure all dependencies installed: `pip install -r requirements.txt`
   - Activate conda environment: `conda activate sos`

2. **"Authentication failed"**
   - Check username/password combination
   - Verify JWT_SECRET_KEY is set
   - Clear browser storage and try again

3. **"Permission denied"**
   - Only superusers can create other admin users
   - Check user role with `GET /admin/me`

4. **"Database errors"**
   - Run `python create_admin.py` to initialize admin tables
   - Check database file permissions

### **Reset Admin Password**
```python
# Emergency password reset
from src.models.user import AdminUser
from src.database import SessionLocal

db = SessionLocal()
user = db.query(AdminUser).filter(AdminUser.username == "admin").first()
user.set_password("NewPassword123!")
db.commit()
```

## File Structure

```
src/
├── auth.py                 # Authentication utilities
├── models/user.py         # AdminUser model
├── routes/admin.py        # Admin API routes  
├── static/admin.html      # Admin frontend
└── main.py               # FastAPI app with admin routes

create_admin.py            # Admin user creation script
SURVEY_QUESTION_MAPPING.md # Question-to-column mapping guide
```

## 📊 Export Data Format

The exported files include **question number prefixes** for easy analysis:

- **Q1_** - Demographics (respondent type, age, income)
- **Q2-Q3_** - Basic information 
- **Q4_** - Task difficulties (multiple choice + other)
- **Q5_** - Task priority rankings (1-7)
- **Q6_** - Service interest (yes/maybe/no)
- **Q7_** - Service priority rankings (1-7)
- **Q8-Q11_** - Access preferences
- **Q12-Q14_** - Pricing preferences
- **Q15_** - Additional suggestions
- **Contact_** - Email, WhatsApp, preferences

**See `SURVEY_QUESTION_MAPPING.md` for complete column documentation.**

---

## 🚀 Quick Start Checklist

- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Generate keys: `python generate_keys.py`
- [ ] Set JWT_SECRET_KEY in environment
- [ ] Create admin user: `python create_admin.py`
- [ ] Start server: `python run_server.py`
- [ ] Access admin: `http://localhost:8000/admin`
- [ ] Login and download data

**The admin area is now fully functional and production-ready!** 🎉
