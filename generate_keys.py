#!/usr/bin/env python3
"""
Generate secure keys for production deployment
Run this script to generate SECRET_KEY and JWT_SECRET_KEY values
"""

import secrets
import string

def generate_secret_key(length=50):
    """Generate a secure random string for use as secret key"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    print("Generated secure keys for production:")
    print("=" * 50)
    print(f"SECRET_KEY={generate_secret_key()}")
    print(f"JWT_SECRET_KEY={generate_secret_key()}")
    print("=" * 50)
    print("Copy these values to your Azure Web App Configuration")
    print("IMPORTANT: Keep these keys secure and never commit them to version control!")
