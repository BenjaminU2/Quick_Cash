from datetime import date, timedelta

# In-memory data store
today = date.today()

INVOICES = [
    {
        "invoiceId": "1",
        "invoiceNumber": "INV-001",
        "supplierName": "Tech Solutions",
        "supplierId": "SUP001",
        "amount": 15000.00,
        "submittedDate": (today - timedelta(days=10)).isoformat(),
        "dueDate": (today + timedelta(days=30)).isoformat(),
        "status": "Approved",
        "earlyPaymentRequested": False,
    },
    {
        "invoiceId": "2",
        "invoiceNumber": "INV-002",
        "supplierName": "Global Supplies",
        "supplierId": "SUP001",
        "amount": 8750.00,
        "submittedDate": (today - timedelta(days=5)).isoformat(),
        "dueDate": (today + timedelta(days=3)).isoformat(),
        "status": "Approved",
        "earlyPaymentRequested": False,
    },
    {
        "invoiceId": "3",
        "invoiceNumber": "INV-003",
        "supplierName": "Local Trading",
        "supplierId": "SUP001",
        "amount": 22500.00,
        "submittedDate": (today - timedelta(days=2)).isoformat(),
        "dueDate": (today + timedelta(days=45)).isoformat(),
        "status": "Pending",
        "earlyPaymentRequested": False,
    },
    {
        "invoiceId": "4",
        "invoiceNumber": "INV-004",
        "supplierName": "Alpha Imports",
        "supplierId": "SUP001",
        "amount": 5200.00,
        "submittedDate": (today - timedelta(days=20)).isoformat(),
        "dueDate": (today + timedelta(days=10)).isoformat(),
        "status": "Funded",
        "earlyPaymentRequested": True,
    },
    {
        "invoiceId": "5",
        "invoiceNumber": "INV-005",
        "supplierName": "Beta Corp",
        "supplierId": "SUP001",
        "amount": 3100.00,
        "submittedDate": (today - timedelta(days=15)).isoformat(),
        "dueDate": (today + timedelta(days=20)).isoformat(),
        "status": "Rejected",
        "earlyPaymentRequested": False,
    },
    {
        "invoiceId": "6",
        "invoiceNumber": "INV-006",
        "supplierName": "Omega Distributors",
        "supplierId": "SUP002",
        "amount": 11000.00,
        "submittedDate": (today - timedelta(days=3)).isoformat(),
        "dueDate": (today + timedelta(days=25)).isoformat(),
        "status": "Approved",
        "earlyPaymentRequested": False,
    },
]


def get_all_invoices():
    return INVOICES


def get_invoice_by_id(invoice_id: str):
    for inv in INVOICES:
        if inv["invoiceId"] == invoice_id:
            return inv
    return None


def update_invoice(invoice_id: str, updates: dict):
    for inv in INVOICES:
        if inv["invoiceId"] == invoice_id:
            inv.update(updates)
            return inv
    return None
