from django.contrib import admin
from .models import Course, Student, Enrolment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "capacity", "published")
    list_filter = ("published",)
    search_fields = ("code", "title")

admin.site.register(Student)
admin.site.register(Enrolment)
