
import time
import random
import requests

from django.core.management.base import BaseCommand
from events.models import Event


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        self.stdout.write("Webhook worker started...")

        while True:
            event = Event.objects.filter(status="pending").first()

            if not event:
                self.stdout.write(f"\n No event of pending")

                time.sleep(2)
                continue

            self.stdout.write(f"\nProcessing event: {event.eid}")

            while event.attempt_count < 5:
                event.attempt_count += 1

                self.stdout.write(
                    f"Attempt {event.attempt_count}/5 for {event.eid}"
                )

                try:
                    r = requests.post(
                        "https://httpbin.org/status/200,500,503",
                        timeout=10
                    )
                    r.raise_for_status()

                    event.status = "delivered"
                    event.last_error = ""
                    event.save()

                    self.stdout.write(
                        self.style.SUCCESS(
                            f"SUCCESS: Event {event.eid} delivered!"
                        )
                    )
                    break

                except requests.RequestException as e:
                    event.last_error = str(e)

                    if event.attempt_count == 5:
                        event.status = "failed"

                    event.save()

                    self.stdout.write(
                        self.style.WARNING(
                            f"FAILED attempt {event.attempt_count}: {e}"
                        )
                    )

                    if event.status == "failed":
                        self.stdout.write(
                            self.style.ERROR(
                                f"Event {event.eid} permanently failed after 5 attempts."
                            )
                        )
                    else:
                        delay = (
                            2 ** (event.attempt_count - 1)
                            + random.uniform(0, 1)
                        )

                        self.stdout.write(
                            f"Retrying in {delay:.2f} seconds..."
                        )
                        time.sleep(delay)
