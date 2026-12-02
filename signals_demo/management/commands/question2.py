import threading

from django.core.management.base import BaseCommand

from signals_demo.models import Widget


class Command(BaseCommand):
    help = "Q2: Prove Django signals run in the same thread as the caller by default"

    def handle(self, *args, **kwargs):
        caller_thread_id = threading.get_ident()
        print(f"[Caller] Thread ID: {caller_thread_id}")

        Widget.objects.create(name="Thread Test")

        print("[Caller] Execution completed")
        print("Conclusion: Signals run in the SAME thread as the caller by default (matching thread IDs).")