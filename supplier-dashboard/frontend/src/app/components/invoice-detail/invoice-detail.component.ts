import { Component, Inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatDividerModule } from '@angular/material/divider';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatSnackBar } from '@angular/material/snack-bar';
import { InvoiceService } from '../../services/invoice.service';
import { EarlyPaymentEligibility, Invoice } from '../../models/invoice.model';

export interface DialogData {
  invoice: Invoice;
}

@Component({
  selector: 'app-invoice-detail',
  standalone: true,
  imports: [
    CommonModule, MatDialogModule, MatButtonModule,
    MatIconModule, MatDividerModule, MatProgressSpinnerModule,
  ],
  templateUrl: './invoice-detail.component.html',
  styleUrls: ['./invoice-detail.component.scss'],
})
export class InvoiceDetailComponent implements OnInit {
  invoice: Invoice;
  eligibility: EarlyPaymentEligibility | null = null;
  loadingEligibility = true;
  eligibilityError = false;
  requestingPayment = false;
  showConfirm = false;
  requestSuccess = false;
  successMessage = '';
  errorMessage = '';

  constructor(
    public dialogRef: MatDialogRef<InvoiceDetailComponent>,
    @Inject(MAT_DIALOG_DATA) public data: DialogData,
    private invoiceService: InvoiceService,
    private snackBar: MatSnackBar,
  ) {
    this.invoice = data.invoice;
  }

  ngOnInit() {
    this.loadingEligibility = true;
    this.eligibilityError = false;

    this.invoiceService.checkEligibility(this.invoice.invoiceId).subscribe({
      next: (eligibility) => {
        setTimeout(() => {
          this.eligibility = eligibility;
          this.loadingEligibility = false;
        });
      },
      error: (err) => {
        setTimeout(() => {
          this.loadingEligibility = false;
          this.eligibilityError = true;
          console.error('Erro ao verificar elegibilidade:', err);
        });
      },
    });
  }

  confirmRequest() {
    this.showConfirm = true;
  }

  cancelConfirm() {
    this.showConfirm = false;
  }

  submitRequest() {
    this.requestingPayment = true;
    this.showConfirm = false;
    this.invoiceService.requestEarlyPayment(this.invoice.invoiceId).subscribe({
      next: (res) => {
        this.requestingPayment = false;
        if (res.success) {
          this.invoice = { ...res.data };
          if (this.eligibility) this.eligibility.eligible = false;
          this.requestSuccess = true;
          this.successMessage = res.message;
        } else {
          this.errorMessage = res.message;
        }
      },
      error: (err) => {
        this.requestingPayment = false;
        this.errorMessage = err?.error?.message || 'Erro ao solicitar antecipação. Tente novamente.';
      },
    });
  }

  retryEligibility() {
    this.eligibilityError = false;
    this.ngOnInit();
  }

  closeAndRefresh() {
    this.dialogRef.close({ refreshNeeded: true });
  }

  statusLabel(status: string): string {
    const map: Record<string, string> = {
      Pending: 'Pendente', Approved: 'Aprovada', Funded: 'Financiada', Rejected: 'Rejeitada',
    };
    return map[status] || status;
  }
}