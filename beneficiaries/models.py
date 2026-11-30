from django.db import models
from customers.models import Customer
#creating models



class Beneficiary(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="beneficiaries")
    name = models.CharField(max_length=150)
    account_number = models.CharField(max_length=30)
    bank_name = models.CharField(max_length=150)
    nickname = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("customer", "account_number")

    def __str__(self):
        return f"{self.name} - {self.account_number}"
