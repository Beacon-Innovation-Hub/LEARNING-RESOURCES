import json

from django.core.management.base import BaseCommand, CommandError

from catalogue.metrics import measure
from catalogue.selectors import baseline_catalogue, optimized_catalogue
from catalogue.services import cached_catalogue, invalidate_catalogue


class Command(BaseCommand):
    help = "Compare bounded local catalogue work; timings are observations, not SLAs."

    def handle(self, *args, **options):
        baseline = baseline_catalogue()
        if len(baseline) != 5 or baseline != optimized_catalogue():
            raise CommandError("Run seed_demo first; equivalent five-row results required")
        invalidate_catalogue()
        result = {
            "baseline": measure(baseline_catalogue),
            "optimized": measure(optimized_catalogue),
            "cache_cold": measure(cached_catalogue, runs=1),
            "cache_warm": measure(cached_catalogue),
        }
        self.stdout.write(json.dumps(result, indent=2))
