import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatDialog } from '@angular/material/dialog';
import { MatSnackBar } from '@angular/material/snack-bar';
import { InvoiceService } from '../../services/invoice.service';
import { Invoice } from '../../models/invoice.model';
import { SummaryCardsComponent } from '../summary-cards/summary-cards.component';
import { InvoiceTableComponent } from '../invoice-table/invoice-table.component';
import { InvoiceDetailComponent } from '../invoice-detail/invoice-detail.component';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, SummaryCardsComponent, InvoiceTableComponent],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.scss'],
})
export class DashboardComponent implements OnInit {
  invoices: Invoice[] = [];
  loading = true;
  error = '';
  supplierId = 'SUP001';

  constructor(
    private invoiceService: InvoiceService,
    private dialog: MatDialog,
    private snackBar: MatSnackBar,
  ) {}

  ngOnInit() {
    this.loadInvoices();
  }

  loadInvoices() {
    this.loading = true;
    this.error = '';
    this.invoiceService.getInvoices(this.supplierId).subscribe({
      next: (data) => {
        this.invoices = data.invoices;
        this.loading = false;
      },
      error: (err) => {
        this.error = 'Não foi possível carregar as faturas. Verifique se o backend está rodando.';
        this.loading = false;
      },
    });
  }

  openDetail(invoice: Invoice) {
    const ref = this.dialog.open(InvoiceDetailComponent, {
      data: { invoice },
      width: '680px',
      maxWidth: '95vw',
      panelClass: 'detail-dialog',
    });

    ref.afterClosed().subscribe(result => {
      if (result?.refreshNeeded) {
        this.loadInvoices();
      }
    });
  }
}
