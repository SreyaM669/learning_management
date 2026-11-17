from django.db import models

# Create your models here.

from django.db import models
from accounts.models import User

class FacultyProfile(models.Model):

    name=models.CharField(max_length=200)

    department=models.CharField(max_length=200)

    experience=models.CharField(max_length=100)

    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    owner=models.OneToOneField(User,on_delete=models.CASCADE.related_name="profile")



class StudentProfile(models.Model):

    name=models.CharField(max_length=200)

    skills=models.CharField(max_length=200,null=True)

    pass_out_year=models.PositiveIntegerField()

    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    created_at=models.DateTimeField(auto_now_add=True)

    created_by=models.OneToOneField(User,on_delete=models.CASCADE)    