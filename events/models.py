from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    photo = models.ImageField(upload_to='event_photos/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    likes = models.ManyToManyField(User, related_name='liked_events', blank=True)
    approved = models.BooleanField(default=False)  # <-- Admin approval

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.title


class Comment(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.body[:20]}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='profile_pics/', default='default.png')

    def __str__(self):
        return self.user.username