"""
Student service for data access operations.
"""

from datetime import datetime
from typing import List, Optional
from app.models.student import Student, StudentCreate, StudentUpdate
from app.services.database import get_database


class StudentService:
    """
    Service layer for student data access operations.
    """
    
    def __init__(self):
        """Initialize the student service with database connection."""
        self.db = get_database()
    
    def create_student(self, student_data: StudentCreate) -> Student:
        """
        Create a new student in the database.
        
        Args:
            student_data: Student data to create
            
        Returns:
            Student: The created student with ID and timestamp
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO students (name, score) VALUES (?, ?)",
                (student_data.name, student_data.score)
            )
            student_id = cursor.lastrowid
            conn.commit()
            
            # Fetch the created student
            return self.get_student(student_id)
    
    def get_student(self, student_id: int) -> Optional[Student]:
        """
        Get a student by ID.
        
        Args:
            student_id: The student's ID
            
        Returns:
            Optional[Student]: The student if found, None otherwise
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, name, score, created_at FROM students WHERE id = ?",
                (student_id,)
            )
            row = cursor.fetchone()
            
            if row:
                created_at = row["created_at"]
                if isinstance(created_at, str):
                    try:
                        created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                    except (ValueError, AttributeError):
                        created_at = datetime.fromisoformat(created_at)
                elif created_at is None:
                    created_at = datetime.now()
                return Student(
                    id=row["id"],
                    name=row["name"],
                    score=row["score"],
                    created_at=created_at
                )
            return None
    
    def get_all_students(self) -> List[Student]:
        """
        Get all students from the database.
        
        Returns:
            List[Student]: List of all students
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, score, created_at FROM students ORDER BY id")
            rows = cursor.fetchall()
            
            students = []
            for row in rows:
                created_at = row["created_at"]
                if isinstance(created_at, str):
                    try:
                        created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                    except (ValueError, AttributeError):
                        created_at = datetime.fromisoformat(created_at)
                elif created_at is None:
                    created_at = datetime.now()
                students.append(Student(
                    id=row["id"],
                    name=row["name"],
                    score=row["score"],
                    created_at=created_at
                ))
            return students
    
    def update_student(self, student_id: int, student_data: StudentUpdate) -> Optional[Student]:
        """
        Update an existing student.
        
        Args:
            student_id: The student's ID
            student_data: Updated student data (only provided fields will be updated)
            
        Returns:
            Optional[Student]: The updated student if found, None otherwise
        """
        # Get existing student
        existing = self.get_student(student_id)
        if not existing:
            return None
        
        # Build update query dynamically based on provided fields
        updates = []
        values = []
        
        if student_data.name is not None:
            updates.append("name = ?")
            values.append(student_data.name)
        
        if student_data.score is not None:
            updates.append("score = ?")
            values.append(student_data.score)
        
        if not updates:
            return existing  # No updates provided
        
        values.append(student_id)
        
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"UPDATE students SET {', '.join(updates)} WHERE id = ?",
                values
            )
            conn.commit()
            
            return self.get_student(student_id)
    
    def delete_student(self, student_id: int) -> bool:
        """
        Delete a student by ID.
        
        Args:
            student_id: The student's ID
            
        Returns:
            bool: True if student was deleted, False if not found
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def count_students(self) -> int:
        """
        Get the total count of students.
        
        Returns:
            int: Total number of students
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM students")
            row = cursor.fetchone()
            return row["count"] if row else 0

