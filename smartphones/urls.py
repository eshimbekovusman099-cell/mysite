from rest_framework.routers import DefaultRouter
from .views import SmartphoneViewSet

router = DefaultRouter()
router.register(r'smartphones', SmartphoneViewSet, basename='smartphones')

urlpatterns = router.urls
