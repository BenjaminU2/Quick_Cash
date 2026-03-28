from django.urls import path
from . import views

urlpatterns = [
    path('invoices/', views.list_invoices, name='list-invoices'),
    path('invoices/<str:invoice_id>/', views.invoice_detail, name='invoice-detail'),
    path('invoices/<str:invoice_id>/early-payment-eligibility/', views.early_payment_eligibility, name='early-payment-eligibility'),
    path('invoices/<str:invoice_id>/early-payment-request/', views.early_payment_request, name='early-payment-request'),
]
