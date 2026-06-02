import os
import sys

# Ensure project directory is on sys.path
project_root = os.path.dirname(__file__)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import the Flask app as `application` for WSGI servers
from app import app as application
