import { Component, Inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatDividerModule } from '@angular/material/divider';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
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
    MatIconModule, MatDividerModule, MatProgressSpinnerModule, MatSnackBarModule,
  ],
  templateUrl: './invoice-detail.component.html',
  styleUrls: ['./invoice-detail.component.scss'],
})
export class InvoiceDetailComponent implements OnInit {
  invoice: Invoice;
  eligibility: EarlyPaymentEligibility | null = null;
  loadingEligibility = true;
  requestingPayment = false;
  showConfirm = false;

  constructor(
    public dialogRef: MatDialogRef<InvoiceDetailComponent>,
    @Inject(MAT_DIALOG_DATA) public data: DialogData,
    private invoiceService: InvoiceService,
    private snackBar: MatSnackBar,
  ) {
    this.invoice = data.invoice;
  }

  ngOnInit() {
    this.invoiceService.checkEligibility(this.invoice.invoiceId).subscribe({
      next: (eligibility) => {
        this.eligibility = eligibility;
        this.loadingEligibility = false;
      },
      error: () => {
        this.loadingEligibility = false;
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
          this.invoice = res.data;
          if (this.eligibility) this.eligibility.eligible = false;
          this.snackBar.open('✅ ' + res.message, 'Fechar', {
            duration: 5000,
            panelClass: 'snack-success',
          });
          this.dialogRef.close({ refreshNeeded: true });
        } else {
          this.snackBar.open('❌ ' + res.message, 'Fechar', { duration: 4000 });
        }
      },
      error: (err) => {
        this.requestingPayment = false;
        const msg = err?.error?.message || 'Erro ao solicitar antecipação.';
        this.snackBar.open('❌ ' + msg, 'Fechar', { duration: 4000 });
      },
    });
  }

  statusLabel(status: string): string {
    const map: Record<string, string> = {
      Pending: 'Pendente', Approved: 'Aprovada', Funded: 'Financiada', Rejected: 'Rejeitada',
    };
    return map[status] || status;
  }
}
