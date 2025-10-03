from datetime import datetime
from django.views.generic.base import TemplateView
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Attendance, Student, Teacher, Classroom, Subject, Grade, Schedule
from .forms import AttendanceForm, StudentForm, TeacherForm, ClassroomForm, SubjectForm, GradeForm, ScheduleForm



class BaseListView(ListView):
    paginate_by = 20

    def get_queryset(self):
        objects = super().get_queryset()
        search = self.request.GET.get('search')
        if search and hasattr(self.model, 'search_fields'):
            query = Q()
            for field in self.model.search_fields:
                query |= Q(**{f'{field}__icontains': search})
            objects = objects.filter(query)
        return objects

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_term'] = self.request.GET.get('search', '')
        return context


#Посещаемость
class AttendanceListView(ListView):
    model = Attendance
    template_name = 'main/attendance/attendance_list.html'
    context_object_name = 'attendances'
    paginate_by = 20

    def get_queryset(self):
        attendances = Attendance.objects.select_related('student', 'subject')
        subject_id = self.request.GET.get('subject')
        classroom_id = self.request.GET.get('classroom')
        name_search = self.request.GET.get('name')
        start_date_str = self.request.GET.get('start_date')
        end_date_str = self.request.GET.get('end_date')

        if subject_id:
            attendances = attendances.filter(subject_id=subject_id)
        if classroom_id:
            attendances = attendances.filter(student__classroom_id=classroom_id)
        if name_search:
            attendances = attendances.filter(studentnameicontains=name_search)  # Исправлено

        try:
            if start_date_str:
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
                attendances = attendances.filter(date__gte=start_date)
            if end_date_str:
                end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
                attendances = attendances.filter(date__lte=end_date)
        except:
            pass

        return attendances.order_by('-date', 'student__name')


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subjects'] = Subject.objects.all()
        context['classrooms'] = Classroom.objects.all()
        context['current_subject'] = self.request.GET.get('subject', '')
        context['current_classroom'] = self.request.GET.get('classroom', '')
        context['start_date'] = self.request.GET.get('start_date', '')
        context['end_date'] = self.request.GET.get('end_date', '')
        return context


class AttendanceCreateView(CreateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'main/attendance/attendance_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Запись о посещаемости добавлена')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('attendance_list')


class AttendanceUpdateView(UpdateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'main/attendance/attendance_form.html'

    def form_valid(self, form):
        messages.info(self.request, 'Запись изменена')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('attendance_list')


class AttendanceDeleteView(DeleteView):
    model = Attendance
    template_name = 'main/attendance/attendance_confirm_delete.html'

    def get_success_url(self):
        messages.warning(self.request, 'Запись удалена')
        return reverse('attendance_list')


class AttendanceDetailView(DetailView):
    model = Attendance
    template_name = 'main/attendance/attendance_detail.html'
    context_object_name = 'attendance'


#Ученики
class StudentListView(BaseListView):
    model = Student
    context_object_name = 'students'
    template_name = 'main/student/student_list.html'
    search_fields = ['name', 'classroom__name']


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'main/student/student_form.html'

    def form_valid(self, form):
        student = form.save()
        messages.success(self.request, f'Ученик {student.name} добавлен')
        return redirect('student_list')

    def get_success_url(self):
        return reverse('student_list')


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'main/student/student_form.html'

    def get_success_url(self):
        return reverse('student_list')


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'main/student/student_confirm_delete.html'

    def get_success_url(self):
        return reverse('student_list')


class StudentDetailView(DetailView):
    model = Student
    context_object_name = 'student'
    template_name = 'main/student/student_detail.html'


#Учителя
class TeacherListView(BaseListView):
    model = Teacher
    context_object_name = 'teachers'
    template_name = 'main/teacher/teacher_list.html'
    search_fields = ['name']


class TeacherCreateView(CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'main/teacher/teacher_form.html'

    def get_success_url(self):
        return reverse('teacher_list')


class TeacherUpdateView(UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'main/teacher/teacher_form.html'

    def get_success_url(self):
        return reverse('teacher_list')


class TeacherDeleteView(DeleteView):
    model = Teacher
    template_name = 'main/teacher/teacher_confirm_delete.html'

    def get_success_url(self):
        return reverse('teacher_list')


class TeacherDetailView(DetailView):
    model = Teacher
    context_object_name = 'teacher'
    template_name = 'main/teacher/teacher_detail.html'


#Классы
class ClassroomListView(ListView):
    model = Classroom
    context_object_name = 'classrooms'
    template_name = 'main/classroom/classroom_list.html'


class ClassroomCreateView(CreateView):
    model = Classroom
    form_class = ClassroomForm
    template_name = 'main/classroom/classroom_form.html'

    def get_success_url(self):
        return reverse('classroom_list')


class ClassroomUpdateView(UpdateView):
    model = Classroom
    form_class = ClassroomForm
    template_name = 'main/classroom/classroom_form.html'

    def get_success_url(self):
        return reverse('classroom_list')


class ClassroomDeleteView(DeleteView):
    model = Classroom
    template_name = 'main/classroom/classroom_confirm_delete.html'

    def get_success_url(self):
        return reverse('classroom_list')


class ClassroomDetailView(DetailView):
    model = Classroom
    context_object_name = 'classroom'
    template_name = 'main/classroom/classroom_detail.html'


#Предметы
class SubjectListView(ListView):
    model = Subject
    context_object_name = 'subject_list'
    template_name = 'main/subject/subject_list.html'


class SubjectCreateView(CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'main/subject/subject_form.html'

    def get_success_url(self):
        return reverse('subject_list')


class SubjectUpdateView(UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'main/subject/subject_form.html'

    def get_success_url(self):
        return reverse('subject_list')


class SubjectDeleteView(DeleteView):
    model = Subject
    template_name = 'main/subject/subject_confirm_delete.html'

    def get_success_url(self):
        return reverse('subject_list')


class SubjectDetailView(DetailView):
    model = Subject
    context_object_name = 'subject'
    template_name = 'main/subject/subject_detail.html'


#Оценки
class GradeListView(ListView):
    model = Grade
    context_object_name = 'grades'
    template_name = 'main/grade/grade_list.html'
    paginate_by = 20

    def get_queryset(self):
        grades = Grade.objects.select_related('student', 'subject', 'student__classroom')

        # Фильтры
        subject_id = self.request.GET.get('subject')
        classroom_id = self.request.GET.get('classroom')
        search_query = self.request.GET.get('q')
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')

        if subject_id:
            grades = grades.filter(subject_id=subject_id)
        if classroom_id:
            grades = grades.filter(student__classroom_id=classroom_id)
        if search_query:
            grades = grades.filter(studentnameicontains=search_query)
        if start_date:
            grades = grades.filter(date__gte=start_date)
        if end_date:
            grades = grades.filter(date__lte=end_date)

        return grades.order_by('-date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subjects'] = Subject.objects.all()
        context['classrooms'] = Classroom.objects.all()
        context['current_subject'] = self.request.GET.get('subject', '')
        context['current_classroom'] = self.request.GET.get('classroom', '')
        context['start_date'] = self.request.GET.get('start_date', '')
        context['end_date'] = self.request.GET.get('end_date', '')

        return context


class GradeCreateView(CreateView):
    model = Grade
    form_class = GradeForm
    template_name = 'main/grade/grade_form.html'

    def get_success_url(self):
        return reverse('grade_list')


class GradeUpdateView(UpdateView):
    model = Grade
    form_class = GradeForm
    template_name = 'main/grade/grade_form.html'

    def get_success_url(self):
        return reverse('grade_list')


class GradeDeleteView(DeleteView):
    model = Grade
    template_name = 'main/grade/grade_confirm_delete.html'

    def get_success_url(self):
        return reverse('grade_list')


class GradeDetailView(DetailView):
    model = Grade
    context_object_name = 'grade'
    template_name = 'main/grade/grade_detail.html'


#Расписание
class ScheduleListView(ListView):
    model = Schedule
    context_object_name = 'schedules'
    template_name = 'main/schedule/schedule_list.html'
    paginate_by = 20

    def get_queryset(self):
        schedules = Schedule.objects.all()
        day = self.request.GET.get('day')
        classroom_id = self.request.GET.get('classroom')
        teacher_name = self.request.GET.get('teacher')
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')

        if day:
            schedules = schedules.filter(day_of_week=day)
        if classroom_id:
            schedules = schedules.filter(classroom_id=classroom_id)
        if teacher_name:
            schedules = schedules.filter(teachernameicontains=teacher_name)
        if start_date:
            schedules = schedules.filter(date__gte=start_date)
        if end_date:
            schedules = schedules.filter(date__lte=end_date)

        return schedules

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classrooms'] = Classroom.objects.all()
        context['days'] = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница']
        context['current_day'] = self.request.GET.get('day', '')
        context['current_classroom'] = self.request.GET.get('classroom', '')
        context['current_teacher'] = self.request.GET.get('teacher', '')
        context['start_date'] = self.request.GET.get('start_date', '')
        context['end_date'] = self.request.GET.get('end_date', '')

        return context


class ScheduleCreateView(CreateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'main/schedule/schedule_form.html'

    def get_success_url(self):
        return reverse('schedule_list')


class ScheduleUpdateView(UpdateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'main/schedule/schedule_form.html'

    def get_success_url(self):
        return reverse('schedule_list')


class ScheduleDeleteView(DeleteView):
    model = Schedule
    template_name = 'main/schedule/schedule_confirm_delete.html'

    def get_success_url(self):
        return reverse('schedule_list')


class ScheduleDetailView(DetailView):
    model = Schedule
    context_object_name = 'schedule'
    template_name = 'main/schedule/schedule_detail.html'


#Главная страница
class HomeView(TemplateView):
    template_name = 'main/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['students_count'] = Student.objects.count()
        context['teachers_count'] = Teacher.objects.count()
        context['classes_count'] = Classroom.objects.count()
        context['recent_attendances'] = Attendance.objects.all().order_by('-date')[:10]

        return context


#Регистрация
class SignUpView(CreateView):
    template_name = 'registration/signup.html'
    success_url = '/'

    def get_form_class(self):
        from .forms import CustomUserCreationForm
        return CustomUserCreationForm

    def form_valid(self, form):
        messages.success(self.request, 'Регистрация прошла успешно!')
        return super().form_valid(form)