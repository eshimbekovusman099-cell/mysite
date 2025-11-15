from rest_framework import viewsets
from .models import Accessuar, Category  # Добавляем импорт модели Category
from .serializers import AccessuarSerializer, CategorySerializer  # Добавляем сериализатор Category

# ViewSet для Accessuar
class AccessuarViewSet(viewsets.ModelViewSet):
    queryset = Accessuar.objects.all()
    serializer_class = AccessuarSerializer

# ViewSet для Category
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
