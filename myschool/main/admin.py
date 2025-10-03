from django.contrib import admin
from .models import Classroom, Teacher, Student, Subject, Grade, Attendance, Schedule


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'email']
    list_filter = ['subject']
    search_fields = ['name']
    raw_id_fields = ['user']



@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'classroom']
    list_filter = ['classroom', 'age']
    search_fields = ['name']
    raw_id_fields = ['user']



@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'grade', 'date']
    list_filter = ['subject', 'grade', 'date']
    search_fields = ['student__name']
    date_hierarchy = 'date'


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'date', 'status']
    list_filter = ['status', 'subject', 'date']
    search_fields = ['student__name']
    date_hierarchy = 'date'



@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ['classroom', 'subject', 'teacher', 'day_of_week']
    list_filter = ['day_of_week', 'classroom']
    search_fields = ['classroomname', 'subjectname']



@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']



@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

