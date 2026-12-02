import time

from django.core.management.base import BaseCommand

from signals_demo.models import Widget


class Command(BaseCommand):
    help = "Q1: Prove Django signals execute synchronously by default"

    def handle(self, *args, **kwargs):
        print("[Caller] 1. Before creating Widget")
        start = time.perf_counter()

        Widget.objects.create(name="Test Widget")

        elapsed = time.perf_counter() - start
        print(f"[Caller] 2. After creating Widget (elapsed: {elapsed:.2f}s)")
        print("Conclusion: Signals run SYNCHRONOUSLY by default (caller blocked until receiver finished).")
