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
    
    
    def post(self,request,*args, **kwargs):
        
        # serializer=StudentSerializer(data=request.data)
        
        name=request.data.get("name")
        dob=request.data.get("dob")
        age=request.data.get("age")
        place=request.data.get("place")
        
        
        Student.objects.create(name=name,dob=dob,age=age,place=place)
        
        return Response(data={"msg":"data created successfully"}) 
    
class StudentDetailView(APIView):
    
    def get(self,request,*args, **kwargs):
        id=kwargs.get("id")
        student=Student.objects.get(id=id)
        serializer=StudentSerializer(student)
        return Response(data=serializer.data)
    
    
    
    def put(self,request,*args, **kwargs):
        id=kwargs.get("id")
        student=Student.objects.get(id=id)
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            student.name=serializer.validated_data.get("name")
            student.dob=serializer.validated_data.get("dob")
            student.age=serializer.validated_data.get("age")
            student.place=serializer.validated_data.get("place")
            student.save()
            return Response(data={"msg":"data updated successfully"})
        else:
            return Response(data=serializer.errors)
        
    def delete(self,request,*args, **kwargs):
        id=kwargs.get("id")
        student=Student.objects.get(id=id)
        student.delete()
        return Response(data={"msg":"data deleted successfully"})    
      
    # def post(self,request,*args, **kwargs):
        
    #     # serializer=StudentSerializer(data=request.data)
        
    #     name=request.data.get("name")
    #     dob=request.data.get("dob")
    #     age=request.data.get("age")
    #     place=request.data.get("place")
        
        
    #     Student.objects.create(name=name,dob=dob,age=age,place=place)
        
    #     return Response(data={"msg":"data created successfully"})     