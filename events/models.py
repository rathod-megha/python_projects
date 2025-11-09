# events/models.py
from django.db import models
from django.utils import timezone

class Event(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField(default=timezone.now)  # use current time as default
    location = models.CharField(max_length=255, default="Main Hall")
