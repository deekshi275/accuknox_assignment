import time

from django.core.management.base import BaseCommand

from signals_demo.models import SyncDemo
from signals_demo.signals import HANDLER_SLEEP_SECONDS, evidence


class Command(BaseCommand):
    help = "Q1 - checks if signals are sync or async"

    def handle(self, *args, **options):
        evidence.clear()
        start = time.perf_counter()
        print("[caller] calling save()")
        SyncDemo.objects.create(name="q1")
        returned_at = time.perf_counter()
        print(f"[caller] save() returned after {returned_at - start:.2f}s")

        finished_at = evidence.get("sync_handler_finished_at")
        if finished_at is not None and finished_at <= returned_at \
                and returned_at - start >= HANDLER_SLEEP_SECONDS:
            self.stdout.write(self.style.SUCCESS(
                "Result: SYNC - save() waited for the handler to finish"))
        else:
            self.stdout.write(self.style.ERROR(
                "Result: ASYNC - save() returned before the handler finished"))
