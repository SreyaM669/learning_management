from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOICES=(
        ("faculty","faculty"),
        ("student","student")
    )

    role=models.CharField(max_length=100,choices=ROLE_CHOICES)

    phone=models.CharField(max_length=15,unique=True)