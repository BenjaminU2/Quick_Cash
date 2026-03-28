export type InvoiceStatus = 'Pending' | 'Approved' | 'Funded' | 'Rejected';

export interface Invoice {
  invoiceId: string;
  invoiceNumber: string;
  supplierName: string;
  supplierId: string;
  amount: number;
  submittedDate: string;
  dueDate: string;
  status: InvoiceStatus;
  earlyPaymentRequested: boolean;
}

export interface EarlyPaymentEligibility {
  eligible: boolean;
  reason: string | null;
  daysAhead: number;
  amount: number;
  netAmount: number | null;
  fee: number | null;
  feeAmount: number | null;
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
  errors: string[];
}

export interface InvoiceListData {
  invoices: Invoice[];
  total: number;
}
