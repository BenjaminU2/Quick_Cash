from django.contrib import admin
from api.models import Invoice

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_id','invoice_number', 'supplier_name',
                     'supplier_id', 'amount', 'submitted_date', 'due_date', 'status')

admin.site.register(Invoice, InvoiceAdmin)
