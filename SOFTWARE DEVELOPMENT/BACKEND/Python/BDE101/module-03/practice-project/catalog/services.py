from django.db.models import Count
from .models import Course

def published_courses():
    return Course.objects.filter(published=True).order_by("code")

def enrolment_report():
    return Course.objects.annotate(registrations=Count("enrolment")).order_by("code")
