from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "main"

urlpatterns = [
    #Главная страница
    path("", views.HomeView.as_view(), name="home"),

    #Посещаемость
    path("attendance/", views.AttendanceListView.as_view(), name="attendance_list"),
    path("attendance/add/", views.AttendanceCreateView.as_view(), name="attendance_add"),
    path("attendance/<int:pk>/", views.AttendanceDetailView.as_view(), name="attendance_detail"),
    path("attendance/<int:pk>/edit/", views.AttendanceUpdateView.as_view(), name="attendance_edit"),
    path("attendance/<int:pk>/delete/", views.AttendanceDeleteView.as_view(), name="attendance_delete"),

    #Ученики
    path("students/", views.StudentListView.as_view(), name="student_list"),
    path("students/add/", views.StudentCreateView.as_view(), name="student_add"),
    path("students/<int:pk>/", views.StudentDetailView.as_view(), name="student_detail"),
    path("students/<int:pk>/edit/", views.StudentUpdateView.as_view(), name="student_edit"),
    path("students/<int:pk>/delete/", views.StudentDeleteView.as_view(), name="student_delete"),

    #Учителя
    path("teachers/", views.TeacherListView.as_view(), name="teacher_list"),
    path("teachers/add/", views.TeacherCreateView.as_view(), name="teacher_add"),
    path("teachers/<int:pk>/", views.TeacherDetailView.as_view(), name="teacher_detail"),
    path("teachers/<int:pk>/edit/", views.TeacherUpdateView.as_view(), name="teacher_edit"),
    path("teachers/<int:pk>/delete/", views.TeacherDeleteView.as_view(), name="teacher_delete"),

    #Классы
    path("classrooms/", views.ClassroomListView.as_view(), name="classroom_list"),
    path("classrooms/add/", views.ClassroomCreateView.as_view(), name="classroom_add"),
    path("classrooms/<int:pk>/", views.ClassroomDetailView.as_view(), name="classroom_detail"),
    path("classrooms/<int:pk>/edit/", views.ClassroomUpdateView.as_view(), name="classroom_edit"),
    path("classrooms/<int:pk>/delete/", views.ClassroomDeleteView.as_view(), name="classroom_delete"),

    #Предметы
    path("subjects/", views.SubjectListView.as_view(), name="subject_list"),
    path("subjects/add/", views.SubjectCreateView.as_view(), name="subject_add"),
    path("subjects/<int:pk>/", views.SubjectDetailView.as_view(), name="subject_detail"),
    path("subjects/<int:pk>/edit/", views.SubjectUpdateView.as_view(), name="subject_edit"),
    path("subjects/<int:pk>/delete/", views.SubjectDeleteView.as_view(), name="subject_delete"),

    #Оценки
    path("grades/", views.GradeListView.as_view(), name="grade_list"),
    path("grades/add/", views.GradeCreateView.as_view(), name="grade_add"),
    path("grades/<int:pk>/", views.GradeDetailView.as_view(), name="grade_detail"),
    path("grades/<int:pk>/edit/", views.GradeUpdateView.as_view(), name="grade_edit"),
    path("grades/<int:pk>/delete/", views.GradeDeleteView.as_view(), name="grade_delete"),

    #Расписание
    path("schedule/", views.ScheduleListView.as_view(), name="schedule_list"),
    path("schedule/add/", views.ScheduleCreateView.as_view(), name="schedule_add"),
    path("schedule/<int:pk>/", views.ScheduleDetailView.as_view(), name="schedule_detail"),
    path("schedule/<int:pk>/edit/", views.ScheduleUpdateView.as_view(), name="schedule_edit"),
    path("schedule/<int:pk>/delete/", views.ScheduleDeleteView.as_view(), name="schedule_delete"),

    #Авторизация
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="/"), name="logout"),
]