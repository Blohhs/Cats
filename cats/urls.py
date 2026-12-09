from rest_framework.routers import SimpleRouter
from django.urls import include, path
from .views import CatViewSet, OwnerViewSet

router = SimpleRouter()
router.register('cats', CatViewSet)
router.register('owners', OwnerViewSet)

urlpatterns = [
    path('', include(router.urls)),
]