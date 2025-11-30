"""
Student model definitions for the application.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class StudentBase(BaseModel):
    """Base model for Student with common fields."""
    name: str = Field(..., min_length=1, description="Student's name")
    score: float = Field(..., ge=0, description="Student's score (must be >= 0)")


class StudentCreate(StudentBase):
    """Model for creating a new student."""
    pass


class StudentUpdate(BaseModel):
    """Model for updating an existing student."""
    name: Optional[str] = Field(None, min_length=1, description="Student's name")
    score: Optional[float] = Field(None, ge=0, description="Student's score (must be >= 0)")


class Student(StudentBase):
    """
    Represents a student with a validated name and score.
    
    Attributes:
        id (int): Unique identifier for the student
        name (str): The student's name. Must be a non-empty string.
        score (float): The student's score. Must be a number >= 0.
        created_at (datetime): Timestamp when the student was created
    """
    id: int = Field(..., description="Unique identifier for the student")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    
    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "John Doe",
                "score": 85.5,
                "created_at": "2024-01-01T12:00:00"
            }
        }


def validate_student(name: str, score: float) -> StudentBase:
    """
    Validate student data and return a StudentBase model.
    
    Args:
        name: Student's name
        score: Student's score
        
    Returns:
        StudentBase: Validated student model
        
    Raises:
        ValidationError: If validation fails
    """
    try:
        return StudentBase(name=name, score=score)
    except ValidationError as e:
        raise ValidationError(f"Invalid student data: {e}")

