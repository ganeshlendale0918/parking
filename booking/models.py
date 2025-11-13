from django.db import models

# Create your models here.
from django.db import models

class Slot(models.Model):
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    duration = models.DurationField()

    def __str__(self):
        return f"{self.date} | {self.start_time} - {self.end_time}"
