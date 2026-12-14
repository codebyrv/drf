from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from drfapp.models import*
from .serializers import StudentSerializer


class StudentView(APIView):
    
    def get(self,request,*args, **kwargs):
        
        student=Student.objects.all()
        serializer=StudentSerializer(student,many=True)
        return Response(data=serializer.data)
    
    
    def post(self, request, *args, **kwargs):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():

            Student.objects.create(**serializer.validated_data)

            return Response(data={"msg": "Data created successfully"})

        else:
            return Response(data=serializer.errors)
        
        
    def post(self, request, *args, **kwargs):

         serializer = StudentSerializer(data=request.data)

         if serializer.is_valid():

            serializer.save()

            return Response(data={"msg": "Data created successfully"})

         else:
            return Response(data=serializer.errors)    
        
    # def post(self,request,*args, **kwargs):
        
    #     # serializer=StudentSerializer(data=request.data)
        
    #     name=request.data.get("name")
    #     dob=request.data.get("dob")
    #     age=request.data.get("age")
    #     place=request.data.get("place")
        
        
    #     Student.objects.create(name=name,dob=dob,age=age,place=place)
        
    #     return Response(data={"msg":"data created successfully"}) 


        
    
class StudentDetailView(APIView):
    
    def get(self,request,*args, **kwargs):
        id=kwargs.get("id")
        student=Student.objects.get(id=id)
        serializer=StudentSerializer(student)
        return Response(data=serializer.data)
    
    
    def put(self,request,id):
        
        student=Student.objects.get(id=id)
        serializer=StudentSerializer(data=request.data,instance=student)
        
        if serializer.is_valid():
            serializer.save()
            return Response(data={"msg":"data updated successfully"})
        
        else:
            return Response(data=serializer.errors)
        
    def delete(self,request,*args, **kwargs):
        id=kwargs.get("id")
        student=Student.objects.get(id=id)
        student.delete()
        return Response(data={"msg":"data deleted successfully"})    
   