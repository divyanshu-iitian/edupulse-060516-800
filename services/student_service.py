import logging
from models.grade import Grade

logger = logging.getLogger(__name__)

def get_grade(grade_id):
    """
    Retrieve a grade by its ID.
    
    Args:
        grade_id (int): The ID of the grade to retrieve.
        
    Returns:
        Grade: The grade object if found, None otherwise.
    """
    try:
        # Assuming get_grade_by_id is defined in repositories/grade_repository.py
        return repository.get_grade_by_id(grade_id)
    except Exception as e:
        logger.error(f"Failed to retrieve grade {grade_id}: {e}")
        return None

def create_grade(grade_data):
    """
    Create a new grade.
    
    Args:
        grade_data (dict): The grade data to create, including student ID, course ID, and grade value.
        
    Returns:
        Grade: The created grade object if successful, None otherwise.
    """
    try:
        # Assuming create_grade is defined in repositories/grade_repository.py
        return repository.create_grade(grade_data)
    except Exception as e:
        logger.error(f"Failed to create grade: {e}")
        return None

def update_grade(grade_id, new_grade_data):
    """
    Update an existing grade.
    
    Args:
        grade_id (int): The ID of the grade to update.
        new_grade_data (dict): The updated grade data.
        
    Returns:
        Grade: The updated grade object if successful, None otherwise.
    """
    try:
        # Assuming update_grade_by_id is defined in repositories/grade_repository.py
        return repository.update_grade_by_id(grade_id, new_grade_data)
    except Exception as e:
        logger.error(f"Failed to update grade {grade_id}: {e}")
        return None

def delete_grade(grade_id):
    """
    Delete a grade.
    
    Args:
        grade_id (int): The ID of the grade to delete.
        
    Returns:
        bool: True if deletion is successful, False otherwise.
    """
    try:
        # Assuming delete_grade_by_id is defined in repositories/grade_repository.py
        return repository.delete_grade_by_id(grade_id)
    except Exception as e:
        logger.error(f"Failed to delete grade {grade_id}: {e}")
        return False

def get_all_grades():
    """
    Retrieve all grades.
    
    Returns:
        list: A list of grade objects if found, an empty list otherwise.
    """
    try:
        # Assuming get_all_grades is defined in repositories/grade_repository.py
        return repository.get_all_grades()
    except Exception as e:
        logger.error(f"Failed to retrieve all grades: {e}")
        return []