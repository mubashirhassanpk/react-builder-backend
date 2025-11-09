"""
Passenger WSGI file for cPanel deployment
This file is the entry point for the application when using Passenger/cPanel
"""
import sys
import os
from pathlib import Path

# Add the application directory to Python path
application_path = Path(__file__).parent
sys.path.insert(0, str(application_path))

# Set environment variables
os.environ.setdefault('PYTHONUNBUFFERED', '1')

# Import the FastAPI app from server_standalone
from server_standalone import app

# Passenger expects 'application' variable (WSGI standard)
application = app
