from django.db import models
from django.contrib.auth.models import User


class todo(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    User = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos')
    task_number = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['User', 'task_number'], name='unique_user_task_number')
        ]


class TaskCounter(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    last_number = models.PositiveIntegerField(default=0)
