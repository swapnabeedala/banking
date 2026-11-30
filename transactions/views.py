from rest_framework import viewsets

from .models import Transaction
from .serializers import TransactionSerializer


class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.select_related("account").all()
    serializer_class = TransactionSerializer
    filterset_fields = ("account", "transaction_type", "status")
    search_fields = ("reference", "description")
    ordering_fields = ("amount", "created_at")
