from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    video_url = models.URLField()
    summary = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
