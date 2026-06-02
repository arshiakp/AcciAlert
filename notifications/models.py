from django.db import models
from django.contrib.auth.models import User

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    priority = models.CharField(max_length=10, choices=[('normal', 'Normal'), ('high', 'High')], default='normal')

    def __str__(self):
        return f"[{self.priority.upper()}] {self.message}"
