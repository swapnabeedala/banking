from django.db import models
from customers.models import Customer


class Loan(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("active", "Active"),
        ("repaid", "Repaid"),
        ("rejected", "Rejected"),
    )

    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="loans")
    principal_amount = models.DecimalField(max_digits=14, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    term_months = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer}: {self.principal_amount}"
