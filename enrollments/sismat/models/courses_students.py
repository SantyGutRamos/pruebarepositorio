from django.db import models
from .base import BaseModel
from .courses import Courses
from .students import Students

class CoursesStudents(BaseModel):
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, db_column='course_id')
    student = models.ForeignKey(Students, on_delete=models.CASCADE, db_column='student_id')
    
    enrollmentDate = models.DateTimeField(auto_now_add=True, db_column='enrollmentdate')

    class Meta:
        db_table = 'courses_students'
        verbose_name_plural = "Courses Students"
        unique_together = ('course', 'student')

    def __str__(self):
        return f"Matrícula: {self.student} en {self.course.courseName}"