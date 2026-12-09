from django.contrib import admin

from apps.orders.models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ["product", "price", "quantity"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "full_name", "phone", "status", "total", "create_at"]
    list_filter = ["status"]
    search_fields = ["full_name", "phone", "user__username"]
    inlines = [OrderItemInline]
