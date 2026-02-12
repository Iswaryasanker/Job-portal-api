from django.shortcuts import render
from rest_framework import generics 
from rest_framework.permissions import IsAuthenticated
from .models import Job 
from .serializers import JobSerializer
# Create your views here.
class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = []
