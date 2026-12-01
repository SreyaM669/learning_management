from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

from django.db.models.signals import post_save

class User(AbstractUser):

    ROLE_CHOICES=(
        ("trainer","trainer"),
        ("student","student")
    )

    role=models.CharField(max_length=100,choices=ROLE_CHOICES,default="student")

    phone=models.CharField(max_length=15,unique=True)




class TrainerProfile(models.Model):


    qualification=models.CharField(max_length=200)

    experience=models.CharField(max_length=100)

    specialization = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)
    
    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    trainer=models.OneToOneField(User,on_delete=models.CASCADE,related_name="trainer_profile")



class StudentProfile(models.Model):

    qualification = models.CharField(max_length=200)

    skills=models.CharField(max_length=200,null=True)

    profile_picture=models.ImageField(upload_to="profile_picture",null=True)

    created_at=models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    student=models.OneToOneField(User,on_delete=models.CASCADE,related_name="student_profile")





def create_trainer_profile(sender,instance,created,**kwargs):

    if created:

        TrainerProfile.objects.create(trainer=instance)

post_save.connect(create_trainer_profile,sender=User)


def create_student_profile(sender,instance,created,**kwargs):

    if created:

        StudentProfile.objects.create(student=instance)

post_save.connect(create_student_profile,sender=User)        
            