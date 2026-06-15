from rest_framework import viewsets
from rest_framework.permissions import AllowAny # Solo si dejas el UserViewSet libre

from .models.users import Users
from .models.teachers import Teachers
from .models.students import Students
from .models.courses import Courses
from .models.courses_students import CoursesStudents

from .serializers import (
    UserSerializer,
    TeacherSerializer, TeacherDetailSerializer,
    StudentSerializer, StudentDetailSerializer,
    CourseSerializer, CourseDetailSerializer,
    CoursesStudentsSerializer, CoursesStudentsDetailSerializer,
)

class UserViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    # Si quieres que cualquiera pueda registrarse, dejas AllowAny. 
    # Si solo los administradores crean usuarios, BORRA esta línea para que pida Token:
    permission_classes = [AllowAny] 
    serializer_class = UserSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teachers.objects.all()
    # SE ELIMINÓ: permission_classes = [AllowAny] -> Ahora hereda IsAuthenticated automáticamente

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return TeacherDetailSerializer
        return TeacherSerializer

    def get_queryset(self):
        if self.action == 'retrieve':
            return Teachers.objects.select_related('user_id')
        return Teachers.objects.all()


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Students.objects.all()
    # SE ELIMINÓ: permission_classes = [AllowAny] -> Pide Token automáticamente

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return StudentDetailSerializer
        return StudentSerializer

    def get_queryset(self):
        if self.action == 'retrieve':
            return Students.objects.select_related('user_id').prefetch_related(
                'coursesstudents_set__course'
            )
        return Students.objects.all()


class CourseViewSet(viewsets.ModelViewSet):
    """
    CRUD completo para Courses protegido con JWT.
    """
    queryset = Courses.objects.all()
    # SE ELIMINÓ: permission_classes = [AllowAny] -> Pide Token automáticamente

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseSerializer

    def get_queryset(self):
        if self.action == 'retrieve':
            return Courses.objects.select_related('teacher_id').prefetch_related(
                'coursesstudents_set__student'
            )
        return Courses.objects.all()


class CoursesStudentsViewSet(viewsets.ModelViewSet):
    queryset = CoursesStudents.objects.all()
    # SE ELIMINÓ: permission_classes = [AllowAny] -> Pide Token automáticamente

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CoursesStudentsDetailSerializer
        return CoursesStudentsSerializer

    def get_queryset(self):
        if self.action == 'retrieve':
            return CoursesStudents.objects.select_related('course', 'student')
        return CoursesStudents.objects.all()