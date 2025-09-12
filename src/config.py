from pydantic_settings import BaseSettings
from typing import List, Union
import os
from pathlib import Path

class Settings(BaseSettings):
    # Application Configuration
    app_name: str = "SOS Senior"
    app_version: str = "1.0.0"
    debug: bool = True

    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000

    # Database Configuration
    database_url: str = "sqlite:///./src/database/app.db"

    # Security Configuration
    secret_key: str = "your-super-secret-key-change-this-in-production"
    jwt_secret_key: str = "your-jwt-secret-key-change-this-in-production"

    # CORS Configuration
    cors_origins: Union[List[str], str] = ["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:8000"]

    # Email Configuration (for future use)
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""

    # WhatsApp Configuration (for future use)
    whatsapp_api_key: str = ""
    whatsapp_phone_number: str = ""

    def get_cors_origins(self) -> List[str]:
        """Get CORS origins as a list, parsing from string if needed"""
        if isinstance(self.cors_origins, str):
            return [origin.strip() for origin in self.cors_origins.split(',') if origin.strip()]
        return self.cors_origins

    class Config:
        env_file = ".env"
        case_sensitive = False

# Create settings instance
settings = Settings()

# Provide uppercase aliases for compatibility with existing code that
# expects attributes like SETTINGS.HOST / SETTINGS.PORT / SETTINGS.APP_NAME
try:
    settings.APP_NAME = settings.app_name
    settings.APP_VERSION = settings.app_version
    settings.DEBUG = settings.debug
    settings.HOST = settings.host
    settings.PORT = settings.port
    settings.DATABASE_URL = settings.database_url
    settings.CORS_ORIGINS = settings.cors_origins
    settings.SECRET_KEY = settings.secret_key
    settings.JWT_SECRET_KEY = settings.jwt_secret_key
except Exception:
    # If assignment fails for any reason, the lowercase attributes still exist
    pass
