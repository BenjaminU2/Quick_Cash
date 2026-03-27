from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from decimal import Decimal
from .models import Invoice
from .serializers import InvoiceSerializer


def api_response(success, data=None, message="", errors=None, http_status=status.HTTP_200_OK):
    """Standard API response wrapper."""
    return Response({
        "success": success,
        "data": data,
        "message": message,
        "errors": errors or []
    }, status=http_status)


@api_view(['GET'])
def invoice_list(request):
    """
    GET /api/invoices?supplierId={id}
    Returns all invoices for a supplier.
    """
    supplier_id = request.query_params.get('supplierId')
    
    if not supplier_id:
        return api_response(
            False,
            message="supplierId is required",
            errors=["Missing supplierId parameter"],
            http_status=status.HTTP_400_BAD_REQUEST
        )
    
    invoices = Invoice.objects.filter(supplier_id=supplier_id)
    serializer = InvoiceSerializer(invoices, many=True)
    
    return api_response(
        True, 
        data=serializer.data, 
        message="Invoices retrieved successfully"
    )


@api_view(['GET'])
def invoice_detail(request, invoice_id):
    """
    GET /api/invoices/{id}
    Returns a single invoice by ID.
    """
    try:
        invoice = Invoice.objects.get(invoice_id=invoice_id)
        serializer = InvoiceSerializer(invoice)
        return api_response(
            True, 
            data=serializer.data, 
            message="Invoice retrieved successfully"
        )
    except Invoice.DoesNotExist:
        return api_response(
            False,
            message="Invoice not found",
            errors=[f"Invoice {invoice_id} not found"],
            http_status=status.HTTP_404_NOT_FOUND
        )


@api_view(['GET'])
def early_payment_eligibility(request, invoice_id):
    """
    GET /api/invoices/{id}/early-payment-eligibility
    Checks eligibility and calculates fee.
    """
    try:
        invoice = Invoice.objects.get(invoice_id=invoice_id)
    except Invoice.DoesNotExist:
        return api_response(
            False,
            message="Invoice not found",
            errors=[f"Invoice {invoice_id} not found"],
            http_status=status.HTTP_404_NOT_FOUND
        )
    
    request_date = timezone.now().date()
    days_until_due = (invoice.due_date.date() - request_date).days
    
    # Rule 1: Status must be APPROVED
    if invoice.status != 'APPROVED':
        reason = "Invoice not yet approved" if invoice.status == 'PENDING' else "Invoice has been rejected"
        return api_response(
            True, 
            data={"isEligible": False, "reason": reason}, 
            message="Eligibility checked"
        )
    
    # Rule 2: Due date must be more than 5 days away
    if days_until_due <= 5:
        return api_response(
            True,
            data={
                "isEligible": False, 
                "reason": "Due date too close (must be more than 5 days away)"
            },
            message="Eligibility checked"
        )
    
    # Rule 3: Calculate fee (1.5% per 30 days, pro-rated)
    fee_rate = (Decimal('1.5') / 30) * days_until_due
    fee = invoice.amount * (fee_rate / 100)
    disbursement_amount = invoice.amount - fee
    
    return api_response(
        True, 
        data={
            "isEligible": True,
            "disbursementAmount": float(disbursement_amount),
            "fee": float(fee),
            "earlyByDays": days_until_due
        }, 
        message="Eligibility checked"
    )


@api_view(['POST'])
def early_payment_request(request, invoice_id):
    """
    POST /api/invoices/{id}/early-payment-request
    Submits an early payment request.
    """
    try:
        invoice = Invoice.objects.get(invoice_id=invoice_id)
    except Invoice.DoesNotExist:
        return api_response(
            False,
            message="Invoice not found",
            errors=[f"Invoice {invoice_id} not found"],
            http_status=status.HTTP_404_NOT_FOUND
        )
    
    request_date = timezone.now().date()
    days_until_due = (invoice.due_date.date() - request_date).days
    
    # Check eligibility
    if invoice.status != 'APPROVED':
        reason = "Invoice not yet approved" if invoice.status == 'PENDING' else "Invoice has been rejected"
        return api_response(
            False,
            message="Invoice not eligible",
            errors=[reason],
            http_status=status.HTTP_400_BAD_REQUEST
        )
    
    if days_until_due <= 5:
        return api_response(
            False,
            message="Invoice not eligible",
            errors=["Due date too close (must be more than 5 days away)"],
            http_status=status.HTTP_400_BAD_REQUEST
        )
    
    # Calculate values
    fee_rate = (Decimal('1.5') / 30) * days_until_due
    fee = invoice.amount * (fee_rate / 100)
    disbursement_amount = invoice.amount - fee
    
    # TODO: Save the early payment request to database
    # For now, just return success
    
    return api_response(
        True, 
        data={
            "invoiceId": invoice_id,
            "disbursementAmount": float(disbursement_amount),
            "fee": float(fee),
            "status": "PENDING"
        }, 
        message="Early payment request submitted successfully"
    )