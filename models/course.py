# models/course.py

from sqlalchemy import Column, Integer, String, Text, Date, Float, ForeignKey
from sqlalchemy.orm import relationship
from .base_model import BaseModel


class Course(BaseModel):
    """
    Represents a course in the database.

    Attributes:
        id (int): Unique identifier for each course.
        title (str): Title of the course.
        description (Text): Description of the course.
        instructor_id (int): Foreign key to the instructor teaching the course.
        start_date (Date): Start date of the course.
        end_date (Date): End date of the course.
        credit_hours (float): Number of credit hours for the course.
    """

    __tablename__ = 'courses'

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    instructor_id = Column(Integer, ForeignKey('instructors.id'), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    credit_hours = Column(Float, nullable=True)

    # Relationship to the Instructor model
    instructor = relationship('Instructor', back_populates='courses')

    def __repr__(self):
        return f"<Course(id={self.id}, title='{self.title}')>"