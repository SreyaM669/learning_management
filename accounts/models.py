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



from accounts.models import User

class TrainerProfile(models.Model):

    name=models.CharField(max_length=200)

    department=models.CharField(max_length=200)

    experience=models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)
    
    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    trainer=models.OneToOneField(User,on_delete=models.CASCADE,related_name="trainer_profile")



class StudentProfile(models.Model):

    name=models.CharField(max_length=200)

    skills=models.CharField(max_length=200,null=True)

    pass_out_year=models.PositiveIntegerField()

    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    created_at=models.DateTimeField(auto_now_add=True)

    created_by=models.OneToOneField(User,on_delete=models.CASCADE,related_name="student_profile")

          