import threading
import time
from unittest import mock

from django.db import transaction
from django.test import TransactionTestCase

from signals_demo import signals
from signals_demo.models import AuditLog, SyncDemo, ThreadDemo, TransactionDemo


class SignalBehaviourTests(TransactionTestCase):
    def setUp(self):
        signals.evidence.clear()

    def test_q1_signals_are_synchronous(self):
        with mock.patch.object(signals, "HANDLER_SLEEP_SECONDS", 1):
            start = time.perf_counter()
            SyncDemo.objects.create(name="t")
            returned_at = time.perf_counter()
        self.assertGreaterEqual(returned_at - start, 1)
        self.assertLessEqual(signals.evidence["sync_handler_finished_at"], returned_at)

    def test_q2_signals_run_in_caller_thread(self):
        ThreadDemo.objects.create(name="t")
        self.assertEqual(signals.evidence["handler_thread_id"], threading.get_ident())

    def test_q3_signals_share_caller_transaction(self):
        with self.assertRaises(RuntimeError):
            with transaction.atomic():
                TransactionDemo.objects.create(name="t")
                self.assertEqual(AuditLog.objects.count(), 1)
                raise RuntimeError("rollback")
        self.assertTrue(signals.evidence["handler_in_atomic_block"])
        self.assertEqual(TransactionDemo.objects.count(), 0)
        self.assertEqual(AuditLog.objects.count(), 0)
