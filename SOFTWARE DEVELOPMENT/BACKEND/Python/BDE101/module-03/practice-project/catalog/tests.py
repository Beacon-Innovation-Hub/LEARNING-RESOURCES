from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import Client, TestCase
from django.urls import reverse
from .forms import CourseForm
from .models import Course, Enrolment, Student
from .services import enrolment_report, published_courses

class CatalogueTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.course = Course.objects.create(code="BDE101", title="Backend Foundations", capacity=30, published=True)
        Course.objects.create(code="DVE101", title="DevOps Foundations", capacity=20, published=True)
        cls.draft = Course.objects.create(code="DRAFT", title="Draft course", capacity=15)
        cls.student = Student.objects.create(student_id="ST001", name="Amina")
        Enrolment.objects.create(student=cls.student, course=cls.course)
        cls.staff = get_user_model().objects.create_user(username="staffdemo", is_staff=True)

    def test_health_and_middleware(self):
        response = self.client.get(reverse("catalog:health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Learning service ready")
        self.assertEqual(response["X-BDE101-Demo"], "module03")
        self.assertEqual(self.client.post(reverse("catalog:health")).status_code, 405)

    def test_mvt_list_excludes_drafts(self):
        response = self.client.get(reverse("catalog:course_list"))
        self.assertTemplateUsed(response, "catalog/course_list.html")
        self.assertContains(response, "Backend Foundations")
        self.assertContains(response, "DevOps Foundations")
        self.assertNotContains(response, "Draft course")

    def test_route_converter_and_missing_record(self):
        self.assertContains(self.client.get(reverse("catalog:course_detail", args=["BDE101"])), "Course code: BDE101")
        self.assertEqual(self.client.get(reverse("catalog:course_detail", args=["MISSING"])).status_code, 404)
        self.assertEqual(self.client.get(reverse("catalog:course_detail", args=["DRAFT"])).status_code, 404)
        self.assertEqual(self.client.post(reverse("catalog:course_detail", args=["BDE101"])).status_code, 405)

    def test_database_constraints(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Course.objects.create(code="BAD", title="Invalid capacity", capacity=0)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Enrolment.objects.create(student=self.student, course=self.course)
        self.assertEqual(Enrolment.objects.count(), 1)

    def test_orm_reports(self):
        self.assertEqual(list(published_courses().values_list("code", flat=True)), ["BDE101", "DVE101"])
        self.assertEqual(list(enrolment_report().values_list("code", "registrations")), [
            ("BDE101", 1), ("DRAFT", 0), ("DVE101", 0)
        ])

    def test_form_validation_and_staff_boundary(self):
        url = reverse("catalog:course_create")
        data = {"code": "FED101", "title": "Frontend", "capacity": 10}
        self.assertEqual(self.client.post(url, data).status_code, 302)
        self.assertFalse(Course.objects.filter(code="FED101").exists())
        self.client.force_login(self.staff)
        response = self.client.post(url, {**data, "capacity": 0})
        self.assertContains(response, "greater than or equal to 1")
        self.assertFalse(Course.objects.filter(code="FED101").exists())
        response = self.client.post(url, data)
        self.assertRedirects(response, reverse("catalog:course_list"))
        self.assertFalse(Course.objects.get(code="FED101").published)
        self.assertFalse(CourseForm(data=data).is_valid())

    def test_csrf_and_admin(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.staff)
        url = reverse("catalog:course_create")
        self.assertEqual(client.post(url, {"code": "X", "title": "Blocked", "capacity": 1}).status_code, 403)
        self.assertContains(client.get(url), "csrfmiddlewaretoken")
        self.assertEqual(self.client.get("/admin/").status_code, 302)

    def test_seed_is_idempotent(self):
        call_command("seed_demo")
        before = (Course.objects.count(), Student.objects.count(), Enrolment.objects.count())
        call_command("seed_demo")
        self.assertEqual(before, (Course.objects.count(), Student.objects.count(), Enrolment.objects.count()))
