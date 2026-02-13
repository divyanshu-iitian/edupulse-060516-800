# main.py
from flask import Flask

app = Flask(__name__)

from config.config import create_routes
from services.student_service import student_service
from services.course_service import course_service
from services.grade_service import grade_service

app = create_routes(student_service, course_service, grade_service)