from rest_framework import viewsets

from .models import Account
from .serializers import AccountSerializer


class AccountViewSet(viewsets.ModelViewSet):
    queryset = Account.objects.select_related("customer").all()
    serializer_class = AccountSerializer
    filterset_fields = ("customer", "account_type", "status")
    search_fields = ("account_number",)
    ordering_fields = ("balance", "created_at")
