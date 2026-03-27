from rest_framework import serializers
from .models import Invoice


class InvoiceSerializer(serializers.ModelSerializer):
    """Serializer for Invoice model."""
    
    class Meta:
        model = Invoice
        fields = '__all__'