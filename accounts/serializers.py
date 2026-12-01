
from rest_framework import serializers

from accounts.models import User,TrainerProfile,StudentProfile

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","email","password","phone","role"]

class TrainerProfileSerializer(serializers.ModelSerializer):

    class Meta:

        model=TrainerProfile

        fields="__all__"

        read_only_fields=["id","trainer","created_at","updated_at"]


class StudentProfileSerializer(serializers.ModelSerializer):

    class Meta:

        model=StudentProfile

        fields="__all__"

        read_only_fields=["id","student","created_at","updated_at"]




