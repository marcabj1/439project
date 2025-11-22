from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r'doctors', DoctorViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
