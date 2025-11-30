"""
FastAPI routes for student management.
"""

from typing import List
from fastapi import APIRouter, HTTPException, status
from app.controllers.students import StudentController
from app.models.student import Student, StudentCreate, StudentUpdate

router = APIRouter(prefix="/api/students", tags=["students"])
controller = StudentController()


@router.get("", response_model=List[Student], summary="Get all students")
async def get_all_students():
    """
    Retrieve all students from the database.
    
    Returns:
        List[Student]: List of all students
    """
    return controller.get_all_students()


@router.get("/{student_id}", response_model=Student, summary="Get student by ID")
async def get_student(student_id: int):
    """
    Retrieve a specific student by ID.
    
    Args:
        student_id: The student's unique identifier
        
    Returns:
        Student: The student data
        
    Raises:
        HTTPException: 404 if student not found
    """
    try:
        return controller.get_student(student_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post("", response_model=Student, status_code=status.HTTP_201_CREATED, summary="Create new student")
async def create_student(student_data: StudentCreate):
    """
    Create a new student.
    
    Args:
        student_data: Student data (name and score)
        
    Returns:
        Student: The created student with ID and timestamp
    """
    try:
        return controller.create_student(student_data.name, student_data.score)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create student: {str(e)}"
        )


@router.put("/{student_id}", response_model=Student, summary="Update student")
async def update_student(student_id: int, student_data: StudentUpdate):
    """
    Update an existing student.
    
    Args:
        student_id: The student's unique identifier
        student_data: Updated student data (only provided fields will be updated)
        
    Returns:
        Student: The updated student
        
    Raises:
        HTTPException: 404 if student not found
    """
    try:
        return controller.update_student(
            student_id,
            name=student_data.name,
            score=student_data.score
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update student: {str(e)}"
        )


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete student")
async def delete_student(student_id: int):
    """
    Delete a student by ID.
    
    Args:
        student_id: The student's unique identifier
        
    Raises:
        HTTPException: 404 if student not found
    """
    success = controller.delete_student(student_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found"
        )


@router.get("/stats/summary", summary="Get student statistics")
async def get_statistics_summary():
    """
    Get comprehensive statistics for all students.
    
    Returns:
        Dict: Statistics including highest, lowest, average, median scores, and total count
    """
    return controller.get_statistics_summary()

