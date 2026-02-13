# services/course_service.py

import logging
from models.course import Course
from repositories.course_repository import CourseRepository

logger = logging.getLogger('EduPulse')

class CourseService:
    def __init__(self, course_repository: CourseRepository):
        self.course_repository = course_repository

    def get_course_by_id(self, course_id: int) -> Course:
        """Retrieve a course by its ID."""
        try:
            return self.course_repository.get_course_by_id(course_id)
        except Exception as e:
            logger.error(f"Error getting course with ID {course_id}: {e}")
            raise

    def create_course(self, course_data: dict) -> Course:
        """Create a new course."""
        try:
            course = Course(**course_data)
            return self.course_repository.create_course(course)
        except Exception as e:
            logger.error(f"Error creating course: {e}")
            raise

    def update_course(self, course_id: int, updated_data: dict) -> Course:
        """Update an existing course."""
        try:
            course = self.get_course_by_id(course_id)
            for key, value in updated_data.items():
                setattr(course, key, value)
            return self.course_repository.update_course(course)
        except Exception as e:
            logger.error(f"Error updating course with ID {course_id}: {e}")
            raise

    def delete_course(self, course_id: int) -> None:
        """Delete a course."""
        try:
            self.course_repository.delete_course(course_id)
        except Exception as e:
            logger.error(f"Error deleting course with ID {course_id}: {e}")
            raise