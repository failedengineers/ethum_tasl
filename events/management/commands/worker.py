
import time
import random
import requests

from django.core.management.base import BaseCommand
from events.models import Event


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        while True:
            event = Event.objects.filter(status="pending").first()

            if not event:
                time.sleep(2)
                continue

            while event.attempt_count < 5:
                event.attempt_count += 1

                try:
                    r = requests.post(
                        "https://httpbin.org/status/200,500,503",
                        timeout=10
                    )
                    r.raise_for_status()

                    event.status = "delivered"
                    event.last_error = ""
                    event.save()
                    break

                except requests.RequestException as e:
                    event.last_error = str(e)

                    if event.attempt_count == 5:
                        event.status = "failed"
                    event.save()

                    if event.status != "failed":
                        time.sleep(2 ** (event.attempt_count - 1) +
                                   random.uniform(0, 1))
