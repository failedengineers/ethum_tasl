from django.db import models

# Create your models here.



class Event(models.Model):
    id = models.CharField(max_length=100, primary_key=True)
    type = models.CharField(max_length=100)
    payload = models.JSONField()

    status = models.CharField(max_length=20, default="pending")
    attempt_count = models.IntegerField(default=0)
    last_error = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.id}-{self.type}'