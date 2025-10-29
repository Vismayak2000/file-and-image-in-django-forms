from django.db import models

class UploadFile(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='uploads/')
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    event_date = models.DateField()
    event_time = models.TimeField()
    duration = models.DurationField()

    def __str__(self):
        return self.title