# utils/helpers.py

import os
from datetime import datetime
import logging


def get_current_timestamp():
    """Returns the current timestamp in ISO format."""
    return datetime.now().isoformat()


def setup_logging(filename):
    """Sets up logging to a file with timestamped name if not already set up."""
    if not hasattr(logging, 'configured'):
        logger = logging.getLogger('EduPulse')
        handler = logging.FileHandler(f'{filename}_{get_current_timestamp()}.log', mode='w')
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.DEBUG)
        setattr(logging, 'configured', True)
    return logging.getLogger('EduPulse')


# services/grade_service.py

from .grade_repository import get_grade_by_id
from ..models.grade import Grade


def create_grade(grade: Grade):
    """Creates a new grade entry."""
    # Logic to create a grade entry in the database
    pass


def update_grade(grade_id, new_data):
    """Updates an existing grade entry."""
    # Logic to update an existing grade entry in the database
    pass


def delete_grade(grade_id):
    """Deletes an existing grade entry."""
    # Logic to delete an existing grade entry from the database
    pass


def get_grades_by_student(student_id):
    """ Retrieves all grades for a specific student. """
    return [get_grade_by_id(id) for id in list_of_ids]


# api/routes.py

from flask import Blueprint, request, jsonify
from services.grade_service import create_grade, update_grade, delete_grade, get_grades_by_student


api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/grades', methods=['POST'])
def create_grade_route():
    """Create a new grade."""
    data = request.json
    grade_id = create_grade(Grade(**data))
    return jsonify({'gradeId': grade_id}), 201


@api_bp.route('/grades/<int:grade_id>', methods=['PUT'])
def update_grade_route(grade_id):
    """Update an existing grade."""
    data = request.json
    update_grade(grade_id, data)
    return '', 204


@api_bp.route('/grades/<int:grade_id>', methods=['DELETE'])
def delete_grade_route(grade_id):
    """Delete an existing grade."""
    delete_grade(grade_id)
    return '', 204


@api_bp.route('/students/<int:student_id>/grades', methods=['GET'])
def get_grades_by_student_route(student_id):
    """Retrieve all grades for a specific student."""
    grades = get_grades_by_student(student_id)
    return jsonify({'grades': [grade.to_dict() for grade in grades]})


# tests/test_grade_service.py

import unittest
from services.grade_service import create_grade, update_grade


class GradeServiceTestCase(unittest.TestCase):

    def test_create_grade(self):
        """Test creating a new grade."""
        # Setup
        grade_data = {'studentId': 1, 'courseId': 2, 'score': 85}
        
        # Act
        grade_id = create_grade(Grade(**grade_data))
        
        # Check
        self.assertIsNotNone(grade_id)


    def test_update_grade(self):
        """Test updating an existing grade."""
        # Setup
        grade_id = create_grade(Grade(studentId=1, courseId=2, score=85))
        new_data = {'score': 90}
        
        # Act
        update_grade(grade_id, new_data)
        
        # Check (Assuming `get_grade_by_id` can fetch the updated grade object via another method or endpoint not shown here)
        updated_grade = get_grade_by_id(grade_id)
        self.assertEqual(updated_grade.score, 90)


if __name__ == '__main__':
    unittest.main()