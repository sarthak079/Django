from django.shortcuts import render
from rest_framework import generics
from myapp.models import Models
from .serializers import MovieSerializer

#for perfroming api testing part we have to convert data from db into json format using serializer
#serializer used to convert data into json formate that can be return by an api
class Movieapp(generics.ListCreateAPIView):
    queryset=Models.objects.all()
    serializer_class=MovieSerializer

class Movieappdetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Models.objects.all()
    serializer_class=MovieSerializer