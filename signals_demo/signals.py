import threading
import time

from django.db import connection
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import AuditLog, SyncDemo, ThreadDemo, TransactionDemo

# receivers save what they saw in here so the commands can check it after save()
evidence = {}

HANDLER_SLEEP_SECONDS = 3


# Q1 - sync or async
@receiver(post_save, sender=SyncDemo)
def slow_handler(sender, instance, **kwargs):
    print(f"[handler] started, sleeping {_sleep_seconds()}s ...")
    time.sleep(_sleep_seconds())
    evidence["sync_handler_finished_at"] = time.perf_counter()
    print("[handler] finished")


# Q2 - same thread?
@receiver(post_save, sender=ThreadDemo)
def thread_handler(sender, instance, **kwargs):
    evidence["handler_thread_id"] = threading.get_ident()
    evidence["handler_thread_name"] = threading.current_thread().name


# Q3 - same transaction?
@receiver(post_save, sender=TransactionDemo)
def transaction_handler(sender, instance, **kwargs):
    evidence["handler_in_atomic_block"] = connection.in_atomic_block
    AuditLog.objects.create(message=f"TransactionDemo {instance.pk} saved")


def _sleep_seconds():
    # read it here (not at import) so the test can patch it to 1 sec
    return HANDLER_SLEEP_SECONDS
