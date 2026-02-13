from typing import List, Optional
import models.grade

class GradeRepository:
    def create_grade(self, grade: models.grade.Grade) -> models.grade.Grade:
        # Implement the logic to create a new grade record in the database
        pass

    def update_grade(self, grade_id: int, updated_grade: models.grade.Grade) -> models.grade.Grade:
        # Implement the logic to update an existing grade record in the database
        pass

    def delete_grade(self, grade_id: int) -> None:
        # Implement the logic to delete a grade record from the database
        pass

    def get_grade_by_id(self, grade_id: int) -> Optional[models.grade.Grade]:
        # Implement the logic to retrieve a grade record by its ID
        pass

    def get_grades_by_student_id(self, student_id: int) -> List[models.grade.Grade]:
        # Implement the logic to retrieve grades for a specific student
        pass

    def get_grades_by_course_id(self, course_id: int) -> List[models.grade.Grade]:
        # Implement the logic to retrieve grades for a specific course
        pass

    async def create_grade_async(self, grade: models.grade.Grade) -> models.grade.Grade:
        # Implement the logic to asynchronously create a new grade record in the database
        pass

    async def update_grade_async(self, grade_id: int, updated_grade: models.grade.Grade) -> models.grade.Grade:
        # Implement the logic to asynchronously update an existing grade record in the database
        pass

    async def delete_grade_async(self, grade_id: int) -> None:
        # Implement the logic to asynchronously delete a grade record from the database
        pass

    async def get_grade_by_id_async(self, grade_id: int) -> Optional[models.grade.Grade]:
        # Implement the logic to asynchronously retrieve a grade record by its ID
        pass

    async def get_grades_by_student_id_async(self, student_id: int) -> List[models.grade.Grade]:
        # Implement the logic to asynchronously retrieve grades for a specific student
        pass

    async def get_grades_by_course_id_async(self, course_id: int) -> List[models.grade.Grade]:
        # Implement the logic to asynchronously retrieve grades for a specific course
        pass