from django.core.management.base import BaseCommand
from django.db import transaction

from signals_demo.models import AuditLog, TransactionDemo
from signals_demo.signals import evidence


class ForceRollback(Exception):
    pass


class Command(BaseCommand):
    help = "Q3 - checks if the receiver runs in the caller's transaction"

    def handle(self, *args, **options):
        evidence.clear()
        # start from empty tables
        TransactionDemo.objects.all().delete()
        AuditLog.objects.all().delete()

        try:
            with transaction.atomic():
                TransactionDemo.objects.create(name="q3")
                # receiver already added an AuditLog row by now
                print(f"[caller] AuditLog rows inside the transaction: "
                      f"{AuditLog.objects.count()}")
                raise ForceRollback  # force a rollback
        except ForceRollback:
            pass

        print(f"[handler] was inside an atomic block: "
              f"{evidence['handler_in_atomic_block']}")
        demo_rows = TransactionDemo.objects.count()
        log_rows = AuditLog.objects.count()
        print(f"[caller] after rollback: TransactionDemo rows = {demo_rows}, "
              f"AuditLog rows = {log_rows}")

        if demo_rows == 0 and log_rows == 0:
            self.stdout.write(self.style.SUCCESS(
                "Result: same transaction - the AuditLog row got rolled back too"))
        else:
            self.stdout.write(self.style.ERROR(
                "Result: separate transaction - the AuditLog row is still there"))
