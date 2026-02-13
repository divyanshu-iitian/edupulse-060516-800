class CourseRepository:
    def __init__(self, db):
        self.db = db

    def get_course_by_id(self, course_id):
        """
        Get a course by its ID.
        
        :param course_id: The ID of the course.
        :return: A Course object if found, None otherwise.
        """
        with self.db.session() as session:
            query = session.query(Course).filter(Course.id == course_id)
            return query.first()

    def add_course(self, course):
        """
        Add a new course to the repository.
        
        :param course: The Course object to add.
        :return: The added Course object.
        """
        with self.db.session() as session:
            session.add(course)
            session.commit()
            return course

    def update_course(self, course):
        """
        Update an existing course in the repository.
        
        :param course: The updated Course object.
        :return: The updated Course object.
        """
        with self.db.session() as session:
            session.merge(course)
            session.commit()
            return course

    def delete_course(self, course_id):
        """
        Delete a course from the repository by its ID.
        
        :param course_id: The ID of the course to delete.
        """
        with self.db.session() as session:
            course = session.query(Course).filter(Course.id == course_id).first()
            if course:
                session.delete(course)
                session.commit()

    def get_all_courses(self):
        """
        Get all courses in the repository.
        
        :return: A list of Course objects.
        """
        with self.db.session() as session:
            return session.query(Course).all()

class CourseRepositoryError(Exception):
    """
    Base exception for errors related to course repository operations.
    """