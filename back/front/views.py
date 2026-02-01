from django.shortcuts import render
from .models import Student
from .serializers import Student_Serializer
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status , mixins , generics , viewsets
from rest_framework.views import APIView
from django.http import Http404
from .paginations import CustomPagination
from .filters import StudentFilter


# Create your views here.

#-----------------func based view--------------------------

# @api_view(['GET' , 'POST' ,'PUT' ,'DELETE'])
# def Render_student(request , id):
#     if request.method == "GET":
#         stu = Student.objects.get(id=id)
#         serializer = Student_Serializer(stu)
#         # json_data  = JSONRenderer().render(serializer.data)
#         return Response(serializer.data)
#     elif request.method == "POST":
#         serializer = Student_Serializer(data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)
#     elif request.method == "PUT":
#         stu = Student.objects.get(id=id)
#         serializer= Student_Serializer(stu , data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)
#     elif request.method == "DELETE":
#         stu = Student.objects.get(id=id)
#         stu.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
        
#--------------------Class based view ------------------

# class studed(APIView):
#     def get_object(self , id):
#         try:
#             return Student.objects.get(id=id)
#         except Student.DoesNotExist :
#             raise Http404
#     def get(self , request):
#         stu = self.get_object(2)
#         serializer = Student_Serializer(stu)
#         return Response(serializer.data)
#     def post(self, request):
#         serializer = Student_Serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
        


#----------------Mixins-------------------

# class studed(mixins.ListModelMixin , mixins.CreateModelMixin , generics.GenericAPIView):
#     queryset = Student.objects.all()
#     serializer_class = Student_Serializer

#     def get(self , request):
#         return self.list(request)
    
#     def post(self , request):
#         return self.create(request)
    
    #for retrieve we use retrieve methon and for delete --> destroy method or read documentation 


#Generics

# class studed(generics.ListCreateAPIView):
#     queryset = Student.objects.all()
#     serializer_class = Student_Serializer
#     pagination_class =CustomPagination
#     # filterset_fields = ['name']
#     filterset_class = StudentFilter


# class StudedDetail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Student.objects.all()
#     serializer_class = Student_Serializer
#     lookup_field = 'id'


# Viewsets also be used for crud operarion


class StudentModelViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = Student_Serializer
    pagination_class =CustomPagination
    filterset_class = StudentFilter