from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CustomerViewSet, RegisterViewSet

router = DefaultRouter()
router.register("", CustomerViewSet, basename="customer")

urlpatterns = [
    path("register/", RegisterViewSet.as_view({"post": "register"}), name="customer-register"),
    path("", include(router.urls)),
]
