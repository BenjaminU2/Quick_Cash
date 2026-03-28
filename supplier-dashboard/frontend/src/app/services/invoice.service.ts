import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { ApiResponse, EarlyPaymentEligibility, Invoice, InvoiceListData } from '../models/invoice.model';

@Injectable({ providedIn: 'root' })
export class InvoiceService {
  private readonly baseUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  getInvoices(supplierId?: string): Observable<InvoiceListData> {
    let params = new HttpParams();
    if (supplierId) {
      params = params.set('supplierId', supplierId);
    }
    return this.http
      .get<ApiResponse<InvoiceListData>>(`${this.baseUrl}/invoices/`, { params })
      .pipe(map(res => res.data));
  }

  getInvoice(id: string): Observable<Invoice> {
    return this.http
      .get<ApiResponse<Invoice>>(`${this.baseUrl}/invoices/${id}/`)
      .pipe(map(res => res.data));
  }

  checkEligibility(id: string): Observable<EarlyPaymentEligibility> {
    return this.http
      .get<ApiResponse<EarlyPaymentEligibility>>(`${this.baseUrl}/invoices/${id}/early-payment-eligibility/`)
      .pipe(map(res => res.data));
  }

  requestEarlyPayment(id: string): Observable<ApiResponse<Invoice>> {
    return this.http.post<ApiResponse<Invoice>>(
      `${this.baseUrl}/invoices/${id}/early-payment-request/`,
      {}
    );
  }
}
