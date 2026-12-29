from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from catalogue.services import enqueue_report


class Command(BaseCommand):
    help = "Persist a local report job without starting a worker."

    def add_arguments(self, parser):
        parser.add_argument("key")

    def handle(self, *args, **options):
        try:
            job = enqueue_report(options["key"])
        except (ValidationError, ValueError) as error:
            raise CommandError("Use a short slug key") from error
        self.stdout.write(f"{job.key}: {job.state}")
