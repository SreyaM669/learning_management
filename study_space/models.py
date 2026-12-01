from django.db import models

# Create your models here.

from accounts.models import TrainerProfile


class Course(models.Model):

    title=models.CharField(max_length=200)

    description=models.TextField(null=True)

    trainer_name=models.CharField(max_length=200)

    created_at=models.DateTimeField(auto_now_add=True)

    trainer=models.ForeignKey(TrainerProfile,on_delete=models.CASCADE,related_name="trainer_profile")