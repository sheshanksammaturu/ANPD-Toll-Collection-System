from django.db import models


class VehicleAccount(models.Model):
    vehicle_number = models.CharField(max_length=20, unique=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.vehicle_number} - Balance: {self.balance}"


class TollTransaction(models.Model):
    vehicle_number = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50)
    transaction_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.amount} - {self.status}"
