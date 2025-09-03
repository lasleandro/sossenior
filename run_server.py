#!/usr/bin/env python3
import os
import sys
import uvicorn

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(__file__))

from src.config import settings

if __name__ == '__main__':
    # Make sure to activate your conda env first:
    # source ~/anaconda3/etc/profile.d/conda.sh && conda activate sos
    uvicorn.run(
        "src.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info"
    )

