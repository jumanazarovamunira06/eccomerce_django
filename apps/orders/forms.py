from django import forms

from apps.orders.models import Order


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "phone", "address"]
        labels = {"full_name": "F.I.Sh.", "phone": "Telefon", "address": "Manzil"}
