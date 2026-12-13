import threading

from django.core.management.base import BaseCommand

from signals_demo.models import ThreadDemo
from signals_demo.signals import evidence


class Command(BaseCommand):
    help = "Q2 - checks if the receiver runs in the caller's thread"

    def handle(self, *args, **options):
        evidence.clear()
        caller_id = threading.get_ident()
        print(f"[caller]  thread id = {caller_id} "
              f"({threading.current_thread().name})")
        ThreadDemo.objects.create(name="q2")
        handler_id = evidence["handler_thread_id"]
        print(f"[handler] thread id = {handler_id} "
              f"({evidence['handler_thread_name']})")

        if caller_id == handler_id:
            self.stdout.write(self.style.SUCCESS(
                "Result: same thread"))
        else:
            self.stdout.write(self.style.ERROR(
                "Result: different thread"))
