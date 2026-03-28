from datetime import date
from .models import get_all_invoices, get_invoice_by_id, update_invoice

MONTHLY_RATE = 0.015  # 1.5% per month
MIN_DAYS_AHEAD = 5


class InvoiceService:

    @staticmethod
    def list_invoices(supplier_id: str = None):
        invoices = get_all_invoices()
        if supplier_id:
            invoices = [inv for inv in invoices if inv["supplierId"] == supplier_id]
        return invoices

    @staticmethod
    def get_invoice(invoice_id: str):
        return get_invoice_by_id(invoice_id)

    @staticmethod
    def check_early_payment_eligibility(invoice_id: str):
        invoice = get_invoice_by_id(invoice_id)
        if not invoice:
            return None

        today = date.today()
        due_date = date.fromisoformat(invoice["dueDate"])
        days_ahead = (due_date - today).days

        # Check status
        if invoice["status"] != "Approved":
            return {
                "eligible": False,
                "reason": f"Fatura com status '{invoice['status']}' não é elegível. Apenas faturas com status 'Approved' podem ser antecipadas.",
                "daysAhead": days_ahead,
                "amount": invoice["amount"],
                "netAmount": None,
                "fee": None,
                "feeAmount": None,
            }

        # Check already requested
        if invoice.get("earlyPaymentRequested"):
            return {
                "eligible": False,
                "reason": "Antecipação já solicitada para esta fatura.",
                "daysAhead": days_ahead,
                "amount": invoice["amount"],
                "netAmount": None,
                "fee": None,
                "feeAmount": None,
            }

        # Check days ahead
        if days_ahead <= MIN_DAYS_AHEAD:
            return {
                "eligible": False,
                "reason": f"Vencimento em {days_ahead} dia(s). São necessários mais de {MIN_DAYS_AHEAD} dias para antecipar.",
                "daysAhead": days_ahead,
                "amount": invoice["amount"],
                "netAmount": None,
                "fee": None,
                "feeAmount": None,
            }

        # Calculate fee (1.5% per month, proportional to days)
        daily_rate = MONTHLY_RATE / 30
        fee_rate = daily_rate * days_ahead
        fee_amount = invoice["amount"] * fee_rate
        net_amount = invoice["amount"] - fee_amount

        return {
            "eligible": True,
            "reason": None,
            "daysAhead": days_ahead,
            "amount": invoice["amount"],
            "netAmount": round(net_amount, 2),
            "fee": round(fee_rate * 100, 4),  # percentage
            "feeAmount": round(fee_amount, 2),
        }

    @staticmethod
    def request_early_payment(invoice_id: str):
        invoice = get_invoice_by_id(invoice_id)
        if not invoice:
            return None, "Fatura não encontrada."

        eligibility = InvoiceService.check_early_payment_eligibility(invoice_id)
        if not eligibility["eligible"]:
            return None, eligibility["reason"]

        updated = update_invoice(invoice_id, {
            "earlyPaymentRequested": True,
            "status": "Funded",
        })

        return updated, None
