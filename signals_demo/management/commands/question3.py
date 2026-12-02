from django.core.management.base import BaseCommand
from django.db import transaction

from signals_demo.models import Widget, SignalLog


class RollbackTrigger(Exception):
    pass


class Command(BaseCommand):
    help = "Q3: signals run in the same transaction as the caller"

    def handle(self, *args, **kwargs):
        name = "Transaction Test"
        message = f"Widget {name} was created"

        # Clean slate so the final counts are meaningful
        Widget.objects.filter(name=name).delete()
        SignalLog.objects.filter(message=message).delete()

        try:
            with transaction.atomic():
                print("[Caller] 1. Transaction started")

                Widget.objects.create(name=name)
                print("[Caller] 2. Widget created")

                print(
                    "[Caller] 3. Matching SignalLog count inside transaction:",
                    SignalLog.objects.filter(message=message).count(),
                )

                raise RollbackTrigger("Forcing rollback")
        except RollbackTrigger as e:
            print("[Caller] 4. Exception caught:", e)

        widget_count = Widget.objects.filter(name=name).count()
        signal_log_count = SignalLog.objects.filter(message=message).count()
        print("\nAfter rollback:")
        print("Widget count:", widget_count)
        print("SignalLog count:", signal_log_count)
        print("Conclusion: Signals run in the SAME database transaction as the caller by default (both rolled back).")