class Grade:
    """
    Represents a grade assigned to a student for a specific course.
    """

    def __init__(self, student_id: int, course_id: int, score: float):
        """
        Initializes a new instance of the Grade class.

        :param student_id: The ID of the student who received the grade.
        :param course_id: The ID of the course to which the grade applies.
        :param score: The numerical score received by the student in the course.
        """
        self.student_id = student_id
        self.course_id = course_id
        self.score = score

    @property
    def student_id(self) -> int:
        """
        Gets the ID of the student who received the grade.

        :return: The ID of the student.
        """
        return self._student_id

    @student_id.setter
    def student_id(self, value: int):
        """
        Sets the ID of the student who received the grade.

        :param value: New value for the student ID.
        """
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Student ID must be a positive integer.")
        self._student_id = value

    @property
    def course_id(self) -> int:
        """
        Gets the ID of the course to which the grade applies.

        :return: The ID of the course.
        """
        return self._course_id

    @course_id.setter
    def course_id(self, value: int):
        """
        Sets the ID of the course to which the grade applies.

        :param value: New value for the course ID.
        """
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Course ID must be a positive integer.")
        self._course_id = value

    @property
    def score(self) -> float:
        """
        Gets the numerical score received by the student in the course.

        :return: The numerical score.
        """
        return self._score

    @score.setter
    def score(self, value: float):
        """
        Sets the numerical score received by the student in the course.

        :param value: New value for the score.
        """
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Score must be a non-negative number.")
        self._score = value