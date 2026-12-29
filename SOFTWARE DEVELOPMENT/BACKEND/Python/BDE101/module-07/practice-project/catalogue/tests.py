from io import StringIO
from unittest.mock import patch

from django.core.cache import cache
from django.core.management import call_command
from django.db import transaction
from django.test import TestCase
from redis.exceptions import RedisError

from .metrics import measure, nearest_rank
from .models import Product, ReportJob
from .selectors import baseline_catalogue, optimized_catalogue
from .services import CACHE_KEY, cached_catalogue, enqueue_report, process_report, rename_product


class CatalogueTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", stdout=StringIO())

    def setUp(self):
        cache.delete(CACHE_KEY)
        self.addCleanup(cache.delete, CACHE_KEY)

    def test_equivalent_results_and_query_counts(self):
        with self.assertNumQueries(11):
            baseline = baseline_catalogue()
        with self.assertNumQueries(2):
            optimized = optimized_catalogue()
        self.assertEqual(baseline, optimized)
        self.assertEqual(len(optimized), 5)

    def test_query_growth(self):
        with self.assertNumQueries(7):
            baseline = baseline_catalogue(3)
        with self.assertNumQueries(2):
            self.assertEqual(optimized_catalogue(3), baseline)

    def test_limit_boundaries(self):
        for value in (0, 21, "5", True):
            with self.assertRaises(ValueError):
                optimized_catalogue(value)

    def test_http_equivalence(self):
        base = self.client.get("/api/v1/catalogue/baseline/?limit=3")
        optimized = self.client.get("/api/v1/catalogue/?limit=3")
        self.assertEqual(base.status_code, 200)
        self.assertEqual(optimized.status_code, 200)
        self.assertEqual(base.json(), optimized.json())
        self.assertEqual(optimized.json()["count"], 3)

    def test_invalid_requests(self):
        for query in ("limit=0", "limit=21", "limit=abc", "limit=2&limit=3", "x=1", "limit=999999"):
            self.assertEqual(self.client.get(f"/api/v1/catalogue/?{query}").status_code, 400)
        self.assertEqual(self.client.post("/api/v1/catalogue/").status_code, 405)
        self.assertEqual(self.client.get("/api/v1/catalogue/cached/?limit=2").status_code, 400)

    def test_cold_and_warm_cache(self):
        with self.assertNumQueries(2):
            cold, hit = cached_catalogue()
        self.assertFalse(hit)
        with self.assertNumQueries(0):
            warm, hit = cached_catalogue()
        self.assertTrue(hit)
        self.assertEqual(cold, warm)

    def test_empty_cache_is_a_hit(self):
        Product.objects.update(active=False)
        self.assertEqual(cached_catalogue(), ([], False))
        with self.assertNumQueries(0):
            self.assertEqual(cached_catalogue(), ([], True))

    def test_invalidate_after_commit(self):
        cached_catalogue()
        with self.captureOnCommitCallbacks(execute=True) as callbacks:
            rename_product("DEMO-01", "Renamed")
            self.assertIsNotNone(cache.get(CACHE_KEY))
        self.assertEqual(len(callbacks), 1)
        self.assertIsNone(cache.get(CACHE_KEY))
        self.assertEqual(cached_catalogue()[0][0]["name"], "Renamed")

    def test_rollback_keeps_cache(self):
        before, _ = cached_catalogue()
        with (
            self.captureOnCommitCallbacks(execute=True) as callbacks,
            self.assertRaises(RuntimeError),
            transaction.atomic(),
        ):
            rename_product("DEMO-01", "Rolled back")
            raise RuntimeError("demo rollback")
        self.assertEqual(callbacks, [])
        self.assertEqual(cached_catalogue(), (before, True))

    def test_redis_error_falls_back(self):
        expected = optimized_catalogue()
        with patch("catalogue.services.cache.get", side_effect=RedisError("demo")), patch(
            "catalogue.services.cache.set", side_effect=RedisError("demo")
        ):
            self.assertEqual(cached_catalogue(), (expected, False))

    def test_persistent_report_and_repeat_processing(self):
        first = enqueue_report("demo-report")
        self.assertEqual(first.pk, enqueue_report("demo-report").pk)
        self.assertEqual(first.state, "queued")
        done = process_report("demo-report")
        again = process_report("demo-report")
        self.assertEqual(done.result, [
            {"category__slug": "accessories", "total": 4},
            {"category__slug": "stationery", "total": 3},
        ])
        self.assertEqual(done.state, "completed")
        self.assertEqual(done.completed_at, again.completed_at)
        self.assertEqual(done.result, again.result)
        self.assertEqual(ReportJob.objects.count(), 1)

    def test_report_failure_rolls_back(self):
        enqueue_report("failed-report")
        with (
            patch("catalogue.services.category_counts", side_effect=RuntimeError("demo")),
            self.assertRaises(RuntimeError),
        ):
            process_report("failed-report")
        job = ReportJob.objects.get(key="failed-report")
        self.assertEqual(job.state, "queued")
        self.assertIsNone(job.result)
        self.assertEqual(process_report("failed-report").state, "completed")

    def test_metrics(self):
        self.assertEqual(nearest_rank([2, 4, 8, 16, 32], 95), 32)
        with self.assertRaises(ValueError):
            nearest_rank([], 95)
        result = measure(optimized_catalogue, runs=3)
        self.assertEqual(result["sql_queries"], [2, 2, 2])
        self.assertGreaterEqual(result["median_ms"], 0)
        self.assertGreaterEqual(result["p95_ms"], result["median_ms"])
