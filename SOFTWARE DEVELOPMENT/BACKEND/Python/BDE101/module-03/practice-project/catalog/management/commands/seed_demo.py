from django.core.management.base import BaseCommand
from catalog.models import Course, Student, Enrolment

class Command(BaseCommand):
    help = "Create synthetic local practice records; never run on a real system."

    def handle(self, *args, **options):
        backend, _ = Course.objects.get_or_create(code="BDE101", defaults={
            "title": "Backend Foundations", "capacity": 30, "published": True,
        })
        Course.objects.get_or_create(code="DVE101", defaults={
            "title": "DevOps Foundations", "capacity": 20, "published": True,
        })
        Course.objects.get_or_create(code="DRAFT", defaults={
            "title": "Draft course", "capacity": 15, "published": False,
        })
        student, _ = Student.objects.get_or_create(student_id="ST001", defaults={"name": "Amina"})
        Enrolment.objects.get_or_create(student=student, course=backend)
        self.stdout.write("Synthetic catalogue ready.")
