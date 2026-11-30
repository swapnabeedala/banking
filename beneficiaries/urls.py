from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import BeneficiaryViewSet

router = DefaultRouter()
router.register("", BeneficiaryViewSet, basename="beneficiary")

urlpatterns = [path("", include(router.urls))]
