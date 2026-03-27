from django.urls import path
from . import views

urlpatterns = [
    # Endpoints da API
    path('api/invoices', views.invoice_list, name='invoice-list'),
    path('api/invoices/<str:invoice_id>', views.invoice_detail, name='invoice-detail'),
    path('api/invoices/<str:invoice_id>/early-payment-eligibility', 
         views.early_payment_eligibility, name='eligibility'),
    path('api/invoices/<str:invoice_id>/early-payment-request',
         views.early_payment_request, name='request'),
]