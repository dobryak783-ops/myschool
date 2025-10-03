from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.timezone import now



class Classroom(models.Model):
    name = models.CharField("Название класса", max_length=20)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Класс"
        verbose_name_plural = "Классы"



class Subject(models.Model):
    name = models.CharField("Название предмета", max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Предмет"
        verbose_name_plural = "Предметы"



class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, blank=True)
    email = models.EmailField(blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        if self.subject:
            return self.name + " (" + str(self.subject) + ")"
        return self.name

    class Meta:
        verbose_name = "Учитель"
        verbose_name_plural = "Учителя"



class Student(models.Model):
    name = models.CharField("ФИО ученика", max_length=100)
    age = models.IntegerField("Возраст", validators=[MinValueValidator(5), MaxValueValidator(20)])
    classroom = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Класс")
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    search_fields = ["name", "classroom__name"]
    def __str__(self):
        if self.classroom:
            return self.name + " (" + str(self.classroom) + ")"
        return self.name

    class Meta:
        verbose_name = "Ученик"
        verbose_name_plural = "Ученики"
        ordering = ['name']


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    date = models.DateField(default=now)

    def __str__(self):
        return self.student.name + " - " + self.subject.name + ": " + str(self.grade)

    class Meta:
        verbose_name = "Оценка"
        verbose_name_plural = "Оценки"



class Attendance(models.Model):
    STATUS = [
        ("present", "Присутствовал"),
        ("absent", "Отсутствовал"),
        ("late", "Опоздал"),
        ("excused", "Уважительная причина"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="Ученик", related_name="attendances")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="Предмет")
    date = models.DateField("Дата")
    status = models.CharField("Статус", max_length=10, choices=STATUS, default="present")

    def str(self):
        status_text = ""
        if self.status == "present":
            status_text = "Присутствовал"
        elif self.status == "absent":
            status_text = "Отсутствовал"
        elif self.status == "late":
            status_text = "Опоздал"
        elif self.status == "excused":
            status_text = "Уважительная причина"

        return str(self.date) + " - " + str(self.student) + " (" + status_text + ")"

    class Meta:
        verbose_name = "Посещаемость"
        verbose_name_plural = "Посещаемость"

class Schedule(models.Model):
    DAYS = [
        ("Понедельник", "Понедельник"),
        ("Вторник", "Вторник"),("Среда", "Среда"),
        ("Четверг", "Четверг"),
        ("Пятница", "Пятница"),
    ]

    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, verbose_name="Класс")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="Предмет")
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name="Учитель")
    day_of_week = models.CharField("День недели", max_length=20, choices=DAYS)
    date = models.DateField("Дата", null=True, blank=True)
    start_time = models.TimeField("Начало")
    end_time = models.TimeField("Окончание")

    def __str__(self):
        return self.classroom.name + " | " + self.subject.name + " | " + self.day_of_week

def get_model_fields(self):
    result = []
    for field in self._meta.fields:
        value = getattr(self, field.name)

        if hasattr(field, 'choices') and field.choices:
            for choice_code, choice_text in field.choices:
                if choice_code == value:
                    value = choice_text
                    break


        if isinstance(field, models.ForeignKey):
            value = str(value) if value else "Не указано"

        field_name = field.verbose_name or field.name
        result.append((field_name, value))

    return result


Classroom.get_fields = get_model_fields
Teacher.get_fields = get_model_fields
Student.get_fields = get_model_fields
Subject.get_fields = get_model_fields
Grade.get_fields = get_model_fields
Attendance.get_fields = get_model_fields
Schedule.get_fields = get_model_fields