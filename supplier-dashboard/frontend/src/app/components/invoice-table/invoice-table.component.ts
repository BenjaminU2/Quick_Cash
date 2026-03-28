import { Component, Input, Output, EventEmitter, OnChanges } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MatTableModule } from '@angular/material/table';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatChipsModule } from '@angular/material/chips';
import { MatTooltipModule } from '@angular/material/tooltip';
import { Invoice, InvoiceStatus } from '../../models/invoice.model';

@Component({
  selector: 'app-invoice-table',
  standalone: true,
  imports: [
    CommonModule, FormsModule,
    MatTableModule, MatButtonModule, MatIconModule,
    MatInputModule, MatSelectModule, MatFormFieldModule,
    MatChipsModule, MatTooltipModule,
  ],
  templateUrl: './invoice-table.component.html',
  styleUrls: ['./invoice-table.component.scss'],
})
export class InvoiceTableComponent implements OnChanges {
  @Input() invoices: Invoice[] = [];
  @Input() loading = false;
  @Output() viewDetail = new EventEmitter<Invoice>();

  displayedColumns = ['invoiceNumber', 'supplierName', 'amount', 'dueDate', 'status', 'actions'];
  filteredInvoices: Invoice[] = [];

  searchTerm = '';
  selectedStatus: InvoiceStatus | '' = '';
  statusOptions: (InvoiceStatus | '')[] = ['', 'Pending', 'Approved', 'Funded', 'Rejected'];

  ngOnChanges() {
    this.applyFilters();
  }

  applyFilters() {
    let data = [...this.invoices];
    if (this.searchTerm) {
      const term = this.searchTerm.toLowerCase();
      data = data.filter(i =>
        i.invoiceNumber.toLowerCase().includes(term) ||
        i.supplierName.toLowerCase().includes(term)
      );
    }
    if (this.selectedStatus) {
      data = data.filter(i => i.status === this.selectedStatus);
    }
    this.filteredInvoices = data;
  }

  statusLabel(status: InvoiceStatus): string {
    const map: Record<InvoiceStatus, string> = {
      Pending: 'Pendente',
      Approved: 'Aprovada',
      Funded: 'Financiada',
      Rejected: 'Rejeitada',
    };
    return map[status] || status;
  }

  isOverdue(invoice: Invoice): boolean {
    return new Date(invoice.dueDate) < new Date() && invoice.status !== 'Funded';
  }
}
