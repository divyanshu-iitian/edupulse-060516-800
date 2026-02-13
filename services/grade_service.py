# services/grade_service.py

import logging
from typing import List, Optional
from models.grade import Grade
from repositories.grade_repository import GradeRepository

logger = logging.getLogger(__name__)

class GradeService:
    def __init__(self, grade_repository: GradeRepository):
        self.grade_repository = grade_repository

    def get_all_grades(self) -> List[Grade]:
        """
        Retrieves all grades.

        Returns:
            List[Grade]: A list of Grade objects.
        """
        try:
            return self.grade_repository.get_all()
        except Exception as e:
            logger.error(f"Error retrieving grades: {e}")
            raise

    def get_grade_by_id(self, grade_id: int) -> Optional[Grade]:
        """
        Retrieves a grade by its ID.

        Args:
            grade_id (int): The ID of the grade to retrieve.

        Returns:
            Optional[Grade]: A Grade object if found, otherwise None.
        """
        try:
            return self.grade_repository.get_by_id(grade_id)
        except Exception as e:
            logger.error(f"Error retrieving grade by ID: {e}")
            raise

    def create_grade(self, grade: Grade) -> Grade:
        """
        Creates a new grade.

        Args:
            grade (Grade): The Grade object to create.

        Returns:
            Grade: The created Grade object.
        """
        try:
            return self.grade_repository.create(grade)
        except Exception as e:
            logger.error(f"Error creating grade: {e}")
            raise

    def update_grade(self, grade_id: int, grade: Grade) -> Grade:
        """
        Updates an existing grade.

        Args:
            grade_id (int): The ID of the grade to update.
            grade (Grade): The updated Grade object.

        Returns:
            Grade: The updated Grade object.
        """
        try:
            return self.grade_repository.update(grade_id, grade)
        except Exception as e:
            logger.error(f"Error updating grade: {e}")
            raise

    def delete_grade(self, grade_id: int) -> None:
        """
        Deletes a grade.

        Args:
            grade_id (int): The ID of the grade to delete.
        """
        try:
            self.grade_repository.delete(grade_id)
        except Exception as e:
            logger.error(f"Error deleting grade: {e}")
            raise