"""
Student controller with business logic for statistics and calculations.
"""

from statistics import mean, median
from typing import Dict, List
from app.models.student import Student
from app.services.student_service import StudentService


class StudentController:
    """
    Controller for student business logic and statistics.
    """
    
    def __init__(self):
        """Initialize the student controller with service layer."""
        self.service = StudentService()
    
    def get_all_students(self) -> List[Student]:
        """
        Get all students.
        
        Returns:
            List[Student]: List of all students
        """
        return self.service.get_all_students()
    
    def get_student(self, student_id: int) -> Student:
        """
        Get a student by ID.
        
        Args:
            student_id: The student's ID
            
        Returns:
            Student: The student
            
        Raises:
            ValueError: If student not found
        """
        student = self.service.get_student(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")
        return student
    
    def create_student(self, name: str, score: float) -> Student:
        """
        Create a new student.
        
        Args:
            name: Student's name
            score: Student's score
            
        Returns:
            Student: The created student
        """
        from app.models.student import StudentCreate
        student_data = StudentCreate(name=name, score=score)
        return self.service.create_student(student_data)
    
    def update_student(self, student_id: int, name: str = None, score: float = None) -> Student:
        """
        Update an existing student.
        
        Args:
            student_id: The student's ID
            name: Updated name (optional)
            score: Updated score (optional)
            
        Returns:
            Student: The updated student
            
        Raises:
            ValueError: If student not found
        """
        from app.models.student import StudentUpdate
        update_data = StudentUpdate(name=name, score=score)
        student = self.service.update_student(student_id, update_data)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")
        return student
    
    def delete_student(self, student_id: int) -> bool:
        """
        Delete a student.
        
        Args:
            student_id: The student's ID
            
        Returns:
            bool: True if deleted, False if not found
        """
        return self.service.delete_student(student_id)
    
    def calculate_highest_score(self, students: List[Student] = None) -> float:
        """
        Calculate the highest score among students.
        
        Args:
            students: List of students. If None, fetches all students.
            
        Returns:
            float: The highest score, or 0 if no students
        """
        if students is None:
            students = self.get_all_students()
        
        if not students:
            return 0.0
        
        return max(student.score for student in students)
    
    def calculate_lowest_score(self, students: List[Student] = None) -> float:
        """
        Calculate the lowest score among students.
        
        Args:
            students: List of students. If None, fetches all students.
            
        Returns:
            float: The lowest score, or 0 if no students
        """
        if students is None:
            students = self.get_all_students()
        
        if not students:
            return 0.0
        
        return min(student.score for student in students)
    
    def calculate_average_score(self, students: List[Student] = None) -> float:
        """
        Calculate the average score of students.
        
        Args:
            students: List of students. If None, fetches all students.
            
        Returns:
            float: The average score, or 0 if no students
        """
        if students is None:
            students = self.get_all_students()
        
        if not students:
            return 0.0
        
        return mean(student.score for student in students)
    
    def calculate_median_score(self, students: List[Student] = None) -> float:
        """
        Calculate the median score of students.
        
        Args:
            students: List of students. If None, fetches all students.
            
        Returns:
            float: The median score, or 0 if no students
        """
        if students is None:
            students = self.get_all_students()
        
        if not students:
            return 0.0
        
        return median(student.score for student in students)
    
    def get_statistics_summary(self) -> Dict[str, float]:
        """
        Get a summary of all student statistics.
        
        Returns:
            Dict[str, float]: Dictionary with highest, lowest, average, and median scores
        """
        students = self.get_all_students()
        
        return {
            "highest_score": self.calculate_highest_score(students),
            "lowest_score": self.calculate_lowest_score(students),
            "average_score": self.calculate_average_score(students),
            "median_score": self.calculate_median_score(students),
            "total_students": len(students)
        }

