from django.db import models

class Message(models.Model):
    full_name = models.CharField(max_length=255)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    
    def __str__(self):
        return self.full_name
