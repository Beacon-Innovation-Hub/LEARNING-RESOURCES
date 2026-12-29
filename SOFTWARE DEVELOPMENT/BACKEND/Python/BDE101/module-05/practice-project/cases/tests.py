import secrets
import time
from unittest.mock import patch
import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import Client
from django.urls import reverse
from rest_framework.test import APIClient, APITestCase
from .authentication import issue_token, verify_token
from .models import Case

class CasebookTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.password = secrets.token_urlsafe(24)
        cls.a = User.objects.create_user(username="member-a", password=cls.password)
        cls.b = User.objects.create_user(username="member-b", password=secrets.token_urlsafe(24))
        cls.reviewer = User.objects.create_user(username="reviewer", password=secrets.token_urlsafe(24))
        group = Group.objects.create(name="case-reviewers")
        cls.reviewer.groups.add(group)
        cls.first = Case.objects.create(owner=cls.a, title="First sample", summary="Fictional record A.")
        cls.second = Case.objects.create(owner=cls.b, title="Second sample", summary="Fictional record B.")

    def setUp(self):
        cache.clear()

    def set_bearer(self, user, client=None):
        client = client if client is not None else self.client
        client.credentials(HTTP_AUTHORIZATION="Bearer " + issue_token(user))
        return client

    def detail(self, case):
        return reverse("case-detail", args=[case.pk])

    def test_password_hash_and_check(self):
        self.assertNotEqual(self.a.password, self.password)
        self.assertTrue(self.a.check_password(self.password))
        self.assertFalse(self.a.check_password("incorrect-sample"))

    def test_anonymous_api_denied(self):
        response = self.client.get(reverse("case-list"))
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response["WWW-Authenticate"], "Bearer")

    def test_owner_queryset_and_detail(self):
        self.set_bearer(self.a)
        response = self.client.get(reverse("case-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual([r["id"] for r in response.json()["results"]], [self.first.pk])
        self.assertEqual(self.client.get(self.detail(self.first)).status_code, 200)
        self.assertEqual(self.client.get(self.detail(self.second)).status_code, 404)

    def test_owner_create_and_update(self):
        self.set_bearer(self.a)
        response = self.client.post(reverse("case-list"), {"title": "New case", "summary": "A sample."}, format="json")
        self.assertEqual(response.status_code, 201)
        case = Case.objects.get(pk=response.json()["id"])
        self.assertEqual(case.owner_id, self.a.pk)
        self.assertEqual(self.client.patch(self.detail(case), {"title": "Revised case"}, format="json").status_code, 200)
        case.refresh_from_db()
        self.assertEqual(case.title, "Revised case")

    def test_cross_owner_write_denied(self):
        self.set_bearer(self.a)
        self.assertEqual(self.client.patch(self.detail(self.second), {"title": "Changed"}, format="json").status_code, 404)
        self.second.refresh_from_db()
        self.assertEqual(self.second.title, "Second sample")

    def test_reviewer_reads_only_other_owners(self):
        self.set_bearer(self.reviewer)
        response = self.client.get(reverse("case-list"))
        self.assertEqual(response.json()["count"], 2)
        self.assertEqual(self.client.get(self.detail(self.first)).status_code, 200)
        self.assertEqual(self.client.patch(self.detail(self.first), {"title": "Changed"}, format="json").status_code, 403)
        response = self.client.post(reverse("case-list"), {"title": "Reviewer sample", "summary": "Fictional."}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["owner_id"], self.reviewer.pk)

    def test_role_changes_apply_to_existing_token(self):
        self.set_bearer(self.reviewer)
        self.assertEqual(self.client.get(self.detail(self.first)).status_code, 200)
        self.reviewer.groups.clear()
        self.assertEqual(self.client.get(self.detail(self.first)).status_code, 404)

    def test_reject_server_managed_fields(self):
        self.set_bearer(self.a)
        response = self.client.post(reverse("case-list"), {
            "title": "New case", "summary": "Fictional.", "owner_id": self.b.pk}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Case.objects.count(), 2)

    def test_reject_blank_oversized_invalid_input(self):
        self.set_bearer(self.a)
        for payload in ({"title": "  ", "summary": "Fictional."},
                        {"title": "A" * 81, "summary": "Fictional."},
                        {"title": "Valid case", "summary": ""}):
            with self.subTest(payload=payload):
                self.assertEqual(self.client.post(reverse("case-list"), payload, format="json").status_code, 400)
        self.assertEqual(Case.objects.count(), 2)

    def test_delete_not_implemented(self):
        self.set_bearer(self.a)
        self.assertEqual(self.client.delete(self.detail(self.first)).status_code, 405)
        self.assertTrue(Case.objects.filter(pk=self.first.pk).exists())

    def test_login_csrf_and_session_rotation(self):
        browser = Client(enforce_csrf_checks=True)
        login = reverse("login")
        initial = browser.get(login)
        self.assertEqual(initial.status_code, 200)
        creds = {"username": self.a.username, "password": self.password}
        self.assertEqual(browser.post(login, creds).status_code, 403)
        csrf = browser.cookies["csrftoken"].value
        session = browser.session
        session["demo"] = "fictional"
        session.save()
        previous = session.session_key
        result = browser.post(login, {**creds, "csrfmiddlewaretoken": csrf})
        self.assertEqual(result.status_code, 302)
        self.assertNotEqual(browser.session.session_key, previous)
        self.assertEqual(browser.get(reverse("portal")).status_code, 200)
        self.assertTrue(browser.cookies["sessionid"]["httponly"])

    def test_session_write_needs_csrf_and_same_origin(self):
        browser = APIClient(enforce_csrf_checks=True)
        browser.force_login(self.a)
        self.assertEqual(browser.get(reverse("portal")).status_code, 200)
        csrf = browser.cookies["csrftoken"].value
        url = self.detail(self.first)
        self.assertEqual(browser.patch(url, {"title": "Revised"}, format="json").status_code, 403)
        self.assertEqual(browser.patch(url, {"title": "Revised"}, format="json", HTTP_X_CSRFTOKEN=csrf,
                                       HTTP_ORIGIN="https://untrusted.example").status_code, 403)
        self.assertEqual(browser.patch(url, {"title": "Revised"}, format="json", HTTP_X_CSRFTOKEN=csrf,
                                       HTTP_ORIGIN="http://testserver").status_code, 200)

    def test_token_issuance_requires_authenticated_session_csrf(self):
        browser = APIClient(enforce_csrf_checks=True)
        url = reverse("token")
        self.assertEqual(browser.post(url).status_code, 403)
        browser.force_login(self.a)
        browser.get(reverse("portal"))
        self.assertEqual(browser.post(url).status_code, 403)
        response = browser.post(url, HTTP_X_CSRFTOKEN=browser.cookies["csrftoken"].value)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["expires_in"], 300)
        self.assertEqual(verify_token(response.json()["access_token"]).pk, self.a.pk)
        self.assertIn("no-store", response["Cache-Control"])
        bearer = self.set_bearer(self.a, APIClient())
        self.assertEqual(bearer.post(url).status_code, 403)

    def test_logout_ends_session_not_short_lived_bearer(self):
        browser = APIClient(enforce_csrf_checks=True)
        browser.force_login(self.a)
        browser.get(reverse("portal"))
        token = issue_token(self.a)
        self.assertEqual(browser.post(reverse("logout"), HTTP_X_CSRFTOKEN=browser.cookies["csrftoken"].value).status_code, 302)
        self.assertEqual(browser.get(reverse("case-list")).status_code, 401)
        browser.credentials(HTTP_AUTHORIZATION="Bearer " + token)
        self.assertEqual(browser.get(reverse("case-list")).status_code, 200)

    def test_invalid_and_expired_token_rejected(self):
        now = int(time.time())
        fixture = {"sub": str(self.a.pk), "iss": settings.JWT_ISSUER, "aud": settings.JWT_AUDIENCE,
                   "iat": now - 301, "exp": now - 1, "jti": "test-expired"}
        self.client.credentials(HTTP_AUTHORIZATION="Bearer " + jwt.encode(fixture, settings.JWT_KEY, algorithm="HS256"))
        self.assertEqual(self.client.get(reverse("case-list")).status_code, 401)
        self.client.credentials(HTTP_AUTHORIZATION="Bearer invalid-fixture")
        self.assertEqual(self.client.get(reverse("case-list")).status_code, 401)

    def test_wrong_audience_issuer_and_signature(self):
        now = int(time.time())
        claims = {"sub": str(self.a.pk), "iss": settings.JWT_ISSUER, "aud": settings.JWT_AUDIENCE,
                  "iat": now, "exp": now + 300, "jti": "test-claims"}
        for payload, key in (({**claims, "aud": "other-service"}, settings.JWT_KEY),
                             ({**claims, "iss": "other-issuer"}, settings.JWT_KEY),
                             (claims, secrets.token_urlsafe(48)),
                             ({k: v for k, v in claims.items() if k != "exp"}, settings.JWT_KEY)):
            self.client.credentials(HTTP_AUTHORIZATION="Bearer " + jwt.encode(payload, key, algorithm="HS256"))
            self.assertEqual(self.client.get(reverse("case-list")).status_code, 401)

    def test_disabled_account_token_rejected(self):
        self.set_bearer(self.a)
        self.a.is_active = False
        self.a.save(update_fields=["is_active"])
        self.assertEqual(self.client.get(reverse("case-list")).status_code, 401)

    def test_same_origin_policy_no_permissive_cors(self):
        self.set_bearer(self.a)
        response = self.client.get(reverse("case-list"), HTTP_ORIGIN="https://untrusted.example")
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("Access-Control-Allow-Origin", response)
        self.assertIn("no-store", response["Cache-Control"])

    def test_account_rate_limit_and_retry_after(self):
        self.set_bearer(self.a)
        url = reverse("case-list")
        for _ in range(20):
            self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.get(url)
        self.assertEqual(response.status_code, 429)
        self.assertIn("Retry-After", response)
        self.set_bearer(self.b)
        self.assertEqual(self.client.get(url).status_code, 200)

    def test_safe_audit_metadata_only(self):
        self.set_bearer(self.a)
        with self.assertLogs("casebook.security", level="INFO") as evidence:
            response = self.client.post(reverse("case-list") + "?note=private-query",
                                        {"title": "Audit sample", "summary": "private-content"}, format="json")
        self.assertEqual(response.status_code, 201)
        output = " ".join(evidence.output)
        self.assertIn("status=201", output)
        self.assertIn("route=case-list", output)
        self.assertNotIn("private-content", output)
        self.assertNotIn("private-query", output)
        self.assertNotIn("Bearer", output)

    def test_provisioning_validates_and_hashes_password(self):
        User = get_user_model()
        User.objects.filter(username="reviewer").update(username="old-reviewer")
        with patch("cases.management.commands.provision_account.getpass", side_effect=["123", "123"]):
            with self.assertRaises(CommandError):
                call_command("provision_account", "reviewer")
        self.assertFalse(User.objects.filter(username="reviewer").exists())
        password = secrets.token_urlsafe(32)
        with patch("cases.management.commands.provision_account.getpass", side_effect=[password, password]):
            call_command("provision_account", "reviewer")
        user = User.objects.get(username="reviewer")
        self.assertTrue(user.check_password(password))
        self.assertTrue(user.groups.filter(name="case-reviewers").exists())
        self.assertEqual(user.support_cases.count(), 1)
