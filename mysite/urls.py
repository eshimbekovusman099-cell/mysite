from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from products.views import ProductViewSet
from airpods.views import AirpodViewSet
from laptops.views import LaptopViewSet
from accessories.views import AccessuarViewSet  # Используем правильное имя ViewSet
from smartphones.views import SmartphoneViewSet
from django.conf import settings
from django.conf.urls.static import static

# Импорты для Swagger
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny

# Настройка Swagger
schema_view = get_schema_view(
    openapi.Info(
        title="My API",
        default_version='v1',
        description="API documentation for laptops, smartphones, products, etc.",
    ),
    public=True,
    permission_classes=(AllowAny,),
)

# Создание DefaultRouter для регистрации всех ViewSet'ов
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='products')
router.register(r'airpods', AirpodViewSet, basename='airpods')
router.register(r'laptops', LaptopViewSet, basename='laptops')
router.register(r'accessories', AccessuarViewSet, basename='accessories')  # Исправлено имя
router.register(r'smartphones', SmartphoneViewSet, basename='smartphones')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  # Подключаем API роутеры

    # Swagger UI для тестирования API
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc-ui'),
]

# Подключаем обработку медиафайлов для изображений
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
