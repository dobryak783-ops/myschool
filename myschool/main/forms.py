from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.exceptions import ValidationError
from .models import Classroom, Teacher, Student, Subject, Grade, Attendance, Schedule


class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }
        labels = {
            'name': 'Название класса'
        }



class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'subject', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'ФИО учителя',
            'subject': 'Предмет',
            'email': 'Email'
        }



class StudentForm(forms.ModelForm):
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 5:
            raise ValidationError('Возраст не может быть меньше 5 лет')
        if age > 20:
            raise ValidationError('Возраст не может быть больше 20 лет')
        return age

    class Meta:
        model = Student
        fields = ['name', 'age', 'classroom']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'classroom': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'name': 'ФИО ученика',
            'age': 'Возраст',
            'classroom': 'Класс'
        }



class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }
        labels = {
            'name': 'Название предмета'
        }



class GradeForm(forms.ModelForm):
    def clean_grade(self):
        grade = self.cleaned_data.get('grade')
        if grade < 1:
            raise ValidationError('Оценка не может быть меньше 1')
        if grade > 5:
            raise ValidationError('Оценка не может быть больше 5')
        return grade


    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date > timezone.now().date():
            raise ValidationError('Нельзя поставить оценку на будущее')
        return date

    class Meta:
        model = Grade
        fields = ['student', 'subject', 'grade', 'date']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'grade': forms.NumberInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'student': 'Ученик',
            'subject': 'Предмет',
            'grade': 'Оценка',
            'date': 'Дата'
        }



class ScheduleForm(forms.ModelForm):
    DAYS = [
        ('Понедельник', 'Понедельник'),
        ('Вторник', 'Вторник'),
        ('Среда', 'Среда'),
        ('Четверг', 'Четверг'),
        ('Пятница', 'Пятница'),
    ]

    days_of_week = forms.MultipleChoiceField(
        choices=DAYS,
        widget=forms.CheckboxSelectMultiple,
        label="Дни недели"
    )
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="Дата начала"
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="Дата окончания"
    )

    class Meta:
        model = Schedule
        fields = ['classroom', 'subject', 'teacher', 'days_of_week', 'start_date', 'end_date', 'start_time', 'end_time']
        widgets = {
            'classroom': forms.Select(attrs={'class': 'form-select'}),
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'teacher': forms.Select(attrs={'class': 'form-select'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
        }
        labels = {
            'classroom': 'Класс',
            'subject': 'Предмет',
            'teacher': 'Учитель',
            'start_time': 'Время начала',
            'end_time': 'Время окончания'
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and start_date > end_date:
            raise ValidationError('Дата начала не может быть позже даты окончания')

        return cleaned_data


class AttendanceForm(forms.ModelForm):
    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date > timezone.now().date():
            raise ValidationError('Нельзя отметить посещаемость на будущее')
        return date

    class Meta:
        model = Attendance
        fields = ['student', 'subject', 'date', 'status']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'student': 'Ученик',
            'subject': 'Предмет',
            'date': 'Дата',
            'status': 'Статус'
        }



class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'username': 'Логин',
            'password1': 'Пароль',
            'password2': 'Повторите пароль'
        }
        help_texts = {
            'username': None
        }