from django.db import models

class Course(models.Model):
    code = models.SlugField(max_length=12, unique=True)
    title = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField()
    published = models.BooleanField(default=False)

    class Meta:
        ordering = ["code"]
        constraints = [
            models.CheckConstraint(condition=models.Q(capacity__gte=1), name="catalog_course_capacity_positive"),
        ]

    def __str__(self):
        return f"{self.code}: {self.title}"


class Student(models.Model):
    student_id = models.CharField(max_length=12, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.student_id


class Enrolment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.PROTECT)
    course = models.ForeignKey(Course, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "course"], name="catalog_unique_enrolment"),
        ]
