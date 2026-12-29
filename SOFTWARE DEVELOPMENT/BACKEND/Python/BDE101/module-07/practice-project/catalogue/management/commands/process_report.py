import json

from django.core.management.base import BaseCommand, CommandError

from catalogue.models import ReportJob
from catalogue.services import process_report


class Command(BaseCommand):
    help = "Manually process one persisted demo report job."

    def add_arguments(self, parser):
        parser.add_argument("key")

    def handle(self, *args, **options):
        try:
            job = process_report(options["key"])
        except ReportJob.DoesNotExist as error:
            raise CommandError("Enqueue the report first") from error
        self.stdout.write(json.dumps({"key": job.key, "state": job.state, "result": job.result}))
