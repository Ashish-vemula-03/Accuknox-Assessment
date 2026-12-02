import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Widget, SignalLog

SIGNAL_DELAY_SECONDS = 1


@receiver(post_save, sender=Widget)
def widget_created_receiver(sender, instance, created, **kwargs):
    if created:
        print(f"[Receiver] Started (thread ID: {threading.get_ident()})")
        time.sleep(SIGNAL_DELAY_SECONDS)
        SignalLog.objects.create(message=f"Widget {instance.name} was created")
        print("[Receiver] Finished")