import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { Invoice } from '../../models/invoice.model';

interface SummaryCard {
  label: string;
  count: number;
  icon: string;
  colorClass: string;
  total?: number;
}

@Component({
  selector: 'app-summary-cards',
  standalone: true,
  imports: [CommonModule, MatCardModule, MatIconModule],
  templateUrl: './summary-cards.component.html',
  styleUrls: ['./summary-cards.component.scss'],
})
export class SummaryCardsComponent {
  @Input() set invoices(value: Invoice[]) {
    this._invoices = value;
    this.buildCards();
  }

  _invoices: Invoice[] = [];
  cards: SummaryCard[] = [];

  buildCards() {
    const inv = this._invoices;
    const total = inv.reduce((s, i) => s + i.amount, 0);
    this.cards = [
      { label: 'Total de Faturas', count: inv.length, icon: 'receipt_long', colorClass: 'card-total', total },
      { label: 'Pendentes', count: inv.filter(i => i.status === 'Pending').length, icon: 'schedule', colorClass: 'card-pending' },
      { label: 'Aprovadas', count: inv.filter(i => i.status === 'Approved').length, icon: 'check_circle', colorClass: 'card-approved' },
      { label: 'Financiadas', count: inv.filter(i => i.status === 'Funded').length, icon: 'payments', colorClass: 'card-funded' },
      { label: 'Rejeitadas', count: inv.filter(i => i.status === 'Rejected').length, icon: 'cancel', colorClass: 'card-rejected' },
    ];
  }
}
