"""
Shared dependencies for FastAPI routes.
"""

from app.services.database import get_database

def get_db():
    """
    Dependency function to get database connection.
    
    Yields:
        Database: Database instance
    """
    db = get_database()
    yield db

