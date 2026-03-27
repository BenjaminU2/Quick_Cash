from django.db import models

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('FUNDED', 'Funded'),
        ('REJECTED', 'Rejected'),
    ]
    
    invoice_id = models.CharField(max_length=50, primary_key=True)
    invoice_number = models.CharField(max_length=50)
    supplier_name = models.CharField(max_length=200)
    supplier_id = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    submitted_date = models.DateTimeField()
    due_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    
    def __str__(self):
        return f"{self.invoice_number} - {self.supplier_name}"