from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .services import InvoiceService


def success_response(data=None, message="", status_code=200):
    return Response({
        "success": True,
        "data": data,
        "message": message,
        "errors": []
    }, status=status_code)


def error_response(message="", errors=None, status_code=400):
    return Response({
        "success": False,
        "data": None,
        "message": message,
        "errors": errors or [message]
    }, status=status_code)


@api_view(['GET'])
def list_invoices(request):
    supplier_id = request.query_params.get('supplierId', None)
    invoices = InvoiceService.list_invoices(supplier_id)
    return success_response(
        data={"invoices": invoices, "total": len(invoices)},
        message="Faturas carregadas com sucesso."
    )


@api_view(['GET'])
def invoice_detail(request, invoice_id):
    invoice = InvoiceService.get_invoice(invoice_id)
    if not invoice:
        return error_response(
            message="Fatura não encontrada.",
            status_code=status.HTTP_404_NOT_FOUND
        )
    return success_response(data=invoice, message="Fatura carregada com sucesso.")


@api_view(['GET'])
def early_payment_eligibility(request, invoice_id):
    result = InvoiceService.check_early_payment_eligibility(invoice_id)
    if result is None:
        return error_response(
            message="Fatura não encontrada.",
            status_code=status.HTTP_404_NOT_FOUND
        )
    return success_response(
        data=result,
        message="Elegibilidade verificada com sucesso."
    )


@api_view(['POST'])
def early_payment_request(request, invoice_id):
    updated_invoice, error = InvoiceService.request_early_payment(invoice_id)
    if error:
        if "não encontrada" in error:
            return error_response(message=error, status_code=status.HTTP_404_NOT_FOUND)
        return error_response(message=error, status_code=status.HTTP_400_BAD_REQUEST)

    return success_response(
        data=updated_invoice,
        message="Antecipação solicitada com sucesso! Sua fatura foi marcada como Funded.",
        status_code=status.HTTP_200_OK
    )
