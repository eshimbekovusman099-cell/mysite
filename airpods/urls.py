from rest_framework.routers import DefaultRouter
from .views import AirpodViewSet

router = DefaultRouter()
router.register(r'airpods', AirpodViewSet, basename='airpods')

urlpatterns = router.urls
