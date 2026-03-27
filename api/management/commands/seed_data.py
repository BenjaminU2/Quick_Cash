from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from api.models import Invoice

class Command(BaseCommand):
    help = 'Popula o banco com dados de exemplo'
    
    def handle(self, *args, **kwargs):
        # Limpar dados existentes
        Invoice.objects.all().delete()
        
        today = timezone.now()
        
        invoices = [
            Invoice(
                invoice_id="1",
                invoice_number="INV-001",
                supplier_name="Tech Solutions Ltda",
                supplier_id="SUP001",
                amount=15000.00,
                submitted_date=today - timedelta(days=10),
                due_date=today + timedelta(days=30),
                status="APPROVED"
            ),
            Invoice(
                invoice_id="2",
                invoice_number="INV-002",
                supplier_name="Global Supplies Inc",
                supplier_id="SUP001",
                amount=8750.50,
                submitted_date=today - timedelta(days=5),
                due_date=today + timedelta(days=3),
                status="APPROVED"
            ),
            Invoice(
                invoice_id="3",
                invoice_number="INV-003",
                supplier_name="Local Trading Co",
                supplier_id="SUP001",
                amount=22500.00,
                submitted_date=today - timedelta(days=15),
                due_date=today + timedelta(days=45),
                status="PENDING"
            ),
            Invoice(
                invoice_id="4",
                invoice_number="INV-004",
                supplier_name="Tech Solutions Ltda",
                supplier_id="SUP001",
                amount=3200.00,
                submitted_date=today - timedelta(days=20),
                due_date=today + timedelta(days=10),
                status="REJECTED"
            ),
            Invoice(
                invoice_id="5",
                invoice_number="INV-005",
                supplier_name="Global Supplies Inc",
                supplier_id="SUP001",
                amount=12450.00,
                submitted_date=today - timedelta(days=2),
                due_date=today + timedelta(days=60),
                status="APPROVED"
            ),
        ]
        
        for invoice in invoices:
            invoice.save()
            self.stdout.write(f"Created: {invoice.invoice_number}")
        
        self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))