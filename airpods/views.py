from rest_framework import viewsets
from .models import Airpod, Category
from .serializers import AirpodSerializer, CategorySerializer

class AirpodViewSet(viewsets.ModelViewSet):
    queryset = Airpod.objects.all()
    serializer_class = AirpodSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
