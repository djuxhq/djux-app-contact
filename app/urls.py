from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ContactLeadViewSet


router = DefaultRouter()
router.register("contact", ContactLeadViewSet, basename="contact")

urlpatterns = [
    path("", include(router.urls)),
]
