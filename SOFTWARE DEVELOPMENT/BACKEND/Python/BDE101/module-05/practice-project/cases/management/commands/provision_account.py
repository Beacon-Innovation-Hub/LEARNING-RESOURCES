"""Interactive, local provisioning; do not pass or record passwords on the command line."""
from getpass import getpass
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from cases.models import Case

class Command(BaseCommand):
    help = "Provision one fictional local account and its sample case."

    def add_arguments(self, parser):
        parser.add_argument("username", choices=["member-a", "member-b", "reviewer"])
    
    @transaction.atomic
    def handle(self, *args, **options):
        username = options["username"]
        User = get_user_model()
        if User.objects.filter(username=username).exists():
            raise CommandError("Account exists; use a different practice account or a clean database.")
        user = User(username=username)
        password = getpass("Choose a unique practice password: ")
        if password != getpass("Confirm password: "):
            raise CommandError("Passwords do not match.")
        try:
            validate_password(password, user=user)
        except ValidationError as exc:
            raise CommandError("; ".join(exc.messages)) from exc
        user.set_password(password)
        user.save()
        if username == "reviewer":
            group, _ = Group.objects.get_or_create(name="case-reviewers")
            user.groups.add(group)
        Case.objects.create(owner=user, title="Sample support case", summary="Fictional local practice only.")
        self.stdout.write(self.style.SUCCESS("Fictional account and case created."))
