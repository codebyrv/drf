
from django.urls import path
from drfapp.views import*



urlpatterns = [
   path("/students",StudentView.as_view()),
   path("/students/detail/<int:id>",StudentDetailView.as_view()),
   
#    path("students/<int:id>/",StudentDetailView.as_view())
]
