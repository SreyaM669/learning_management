"""
URL configuration for learning_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import TrainercreateView,StudentcreateView,UserCreateView,TrainerDetailView
from accounts.views import TrainerUpdateView
from rest_framework.authtoken.views import ObtainAuthToken

from study_space.views import CourseListCreateView
from study_space.views import CourseRetrieveUpdateDeleteView



urlpatterns = [
    path('admin/', admin.site.urls),

    path('trainer/register/',TrainercreateView.as_view()),
    path('student/register/',StudentcreateView.as_view()),

    path('trainer/token/',ObtainAuthToken.as_view()),
    path('profile/me/',TrainerDetailView.as_view()),
    path('profile/complete/',TrainerUpdateView.as_view()),


    #Course

    path('course/',CourseListCreateView.as_view()),
    path('course/<int:pk>/',CourseRetrieveUpdateDeleteView.as_view()),
]

    

