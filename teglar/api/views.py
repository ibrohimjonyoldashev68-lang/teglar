from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Teg
from .serializer import TegSerializer


class TegListCreate(generics.ListCreateAPIView):
    queryset = Teg.objects.all().order_by('-created')
    serializer_class = TegSerializer


class TegRetrieveUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teg.objects.all()
    serializer_class = TegSerializer