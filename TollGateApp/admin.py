from django.contrib import admin
from .models import VehicleAccount, TollTransaction


@admin.register(VehicleAccount)
class VehicleAccountAdmin(admin.ModelAdmin):
    list_display = ("vehicle_number", "balance")
    search_fields = ("vehicle_number",)


@admin.register(TollTransaction)
class TollTransactionAdmin(admin.ModelAdmin):
    list_display = ("vehicle_number", "amount", "status", "transaction_date")
    search_fields = ("vehicle_number", "status")
    list_filter = ("status", "transaction_date")
