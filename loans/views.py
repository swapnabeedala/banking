from rest_framework import viewsets

from .models import Loan
from .serializers import LoanSerializer


class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.select_related("customer").all()
    serializer_class = LoanSerializer
    filterset_fields = ("customer", "status")
    ordering_fields = ("principal_amount", "created_at")
