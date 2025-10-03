from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Student, Teacher

@receiver(post_save, sender=User)
def make_student_profile(instance, created):
    if created:
        username = instance.username.lower()
        if 'student' in username or 'ученик' in username:
            if instance.first_name:
                full_name = f"{instance.first_name} {instance.last_name or ''}".strip()
            else:
                full_name = instance.username

            Student.objects.create(
                user=instance,
                name=full_name,
                age=15,
                classroom=None
            )

@receiver(post_save, sender=User)
def make_teacher_profile(instance, created,):
    if created:
        username = instance.username.lower()
        if 'teacher' in username or 'учитель' in username:
            if instance.first_name:
                full_name = f"{instance.first_name} {instance.last_name or ''}".strip()
            else:
                full_name = instance.username

            Teacher.objects.create(
                user=instance,
                name=full_name,
                email=instance.email,
                subject=None
            )