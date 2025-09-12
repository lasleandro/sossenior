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
    jwt_secret_key: str = "your-jwt-secret-key-change-this-in-production"
    jwt_access_token_expire_hours: int = 24
    
    # CORS Configuration
    cors_origins: Union[List[str], str] = ["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:8000"]

    # Admin Configuration
    admin_items_per_page: int = 50
    max_export_rows: int = 10000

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
