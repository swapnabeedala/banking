from rest_framework import viewsets

from .models import Beneficiary
from .serializers import BeneficiarySerializer


class BeneficiaryViewSet(viewsets.ModelViewSet):
    queryset = Beneficiary.objects.select_related("customer").all()
    serializer_class = BeneficiarySerializer
    filterset_fields = ("customer", "is_active")
    search_fields = ("name", "account_number", "bank_name", "nickname")
