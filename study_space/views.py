from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework.views import APIView

from rest_framework import authentication,permissions
from study_space.models import Course
from study_space.serializers import CourseSerializer
from rest_framework.response import Response
from accounts.models import TrainerProfile





class CourseListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        trainer=TrainerProfile.objects.get(trainer=request.user)

        qs=Course.objects.filter(trainer=trainer)

        serializer_instance=CourseSerializer(qs,many=True)

        return Response (serializer_instance.data)

    def post(self,request):

        trainer=TrainerProfile.objects.get(trainer=request.user)

        form_data=request.data

        serializer_instance=CourseSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(trainer=trainer)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)


        
class CourseRetrieveUpdateDeleteView(APIView):

     authentication_classes=[authentication.TokenAuthentication]
     permission_classes=[permissions.IsAuthenticated]

     def get(self,request,pk=None):

         qs=get_object_or_404(Course,id=pk)

         self.check_object_permissions(request,qs)

         serializer_instance=CourseSerializer(qs)

         return Response(data=serializer_instance.data)


     def put(self,request,pk=None):

         form_data=request.data

         course_object=get_object_or_404(Course,id=pk)

         self.check_object_permissions(request,course_object)

         serializer_instance=CourseSerializer(data=form_data,instance=course_object)

         if serializer_instance.is_valid():

             serializer_instance.save()

             return Response (data=serializer_instance.data)

         else:

             return Response(data=serializer_instance.errors)


     def delete(self,request,pk=None):

         Course_object=get_object_or_404(Course,id=pk)

         self.check_object_permissions(request,Course_object)

         Course_object.delete()

         response_data={"message":"deleted..."}

         return Response(data=response_data)  

         
    


        

