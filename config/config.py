# config/config.py

from flask import Flask
from .api_routes import create_routes
from ..services import student_service, course_service, grade_service

def init_app():
    app = Flask(__name__)
    
    app.register_blueprint(create_routes(student_service, course_service, grade_service))
    
    return app