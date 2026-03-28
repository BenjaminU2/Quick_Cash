# 🏦 SupplierPay — Supplier Dashboard

Dashboard full-stack para gestão de faturas com funcionalidade de antecipação de pagamento.

**Stack:** Django REST Framework (backend) + Angular 17 + Angular Material (frontend)

---

## 📁 Estrutura do Projeto

```
supplier-dashboard/
├── backend/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   └── urls.py
│   ├── invoices/
│   │   ├── __init__.py
│   │   ├── models.py       # Dados em memória
│   │   ├── services.py     # Regras de negócio
│   │   ├── views.py        # Endpoints da API
│   │   └── urls.py         # Rotas
│   ├── manage.py
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── components/
    │   │   │   ├── dashboard/          # Página principal
    │   │   │   ├── summary-cards/      # Cards de resumo
    │   │   │   ├── invoice-table/      # Tabela com filtros
    │   │   │   └── invoice-detail/     # Modal de detalhes
    │   │   ├── interceptors/
    │   │   │   └── auth.interceptor.ts # Header mock de auth
    │   │   ├── models/
    │   │   │   └── invoice.model.ts    # Interfaces TypeScript
    │   │   ├── services/
    │   │   │   └── invoice.service.ts  # Chamadas à API
    │   │   ├── app.component.ts
    │   │   └── app.config.ts
    │   ├── index.html
    │   ├── main.ts
    │   └── styles.scss
    ├── angular.json
    ├── package.json
    └── tsconfig.json
```

---

## 🚀 Como Rodar

### Pré-requisitos
- Python 3.10+
- Node.js 18+ e npm
- Angular CLI: `npm install -g @angular/cli`

---

### ▶️ Backend (Django)

```bash
# 1. Entrar na pasta do backend
cd supplier-dashboard/backend

# 2. Criar e ativar ambiente virtual
python -m venv venv

# Linux/Mac:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar o servidor
python manage.py runserver 8000
```

✅ Backend rodando em: **http://localhost:8000**

---

### ▶️ Frontend (Angular)

```bash
# Em outro terminal — entrar na pasta do frontend
cd supplier-dashboard/frontend

# 1. Instalar dependências
npm install

# 2. Rodar o servidor de desenvolvimento
ng serve
```

✅ Frontend rodando em: **http://localhost:4200**

---

## 🔌 Endpoints da API

Base URL: `http://localhost:8000/api`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/invoices/` | Lista todas as faturas |
| `GET` | `/invoices/?supplierId=SUP001` | Filtra por fornecedor |
| `GET` | `/invoices/{id}/` | Detalhe de uma fatura |
| `GET` | `/invoices/{id}/early-payment-eligibility/` | Verifica elegibilidade para antecipação |
| `POST` | `/invoices/{id}/early-payment-request/` | Solicita antecipação |

### Exemplo de resposta padrão
```json
{
  "success": true,
  "data": { ... },
  "message": "Faturas carregadas com sucesso.",
  "errors": []
}
```

### Exemplo — Verificar Elegibilidade (INV-001)
```bash
curl http://localhost:8000/api/invoices/1/early-payment-eligibility/
```
```json
{
  "success": true,
  "data": {
    "eligible": true,
    "reason": null,
    "daysAhead": 30,
    "amount": 15000.0,
    "netAmount": 14325.0,
    "fee": 1.5,
    "feeAmount": 675.0
  }
}
```

---

## 📋 Dados de Exemplo (supplierId = SUP001)

| ID | Número | Fornecedor | Valor | Vencimento | Status |
|----|--------|------------|-------|------------|--------|
| 1 | INV-001 | Tech Solutions | R$ 15.000 | +30 dias | ✅ Approved |
| 2 | INV-002 | Global Supplies | R$ 8.750 | +3 dias | ✅ Approved |
| 3 | INV-003 | Local Trading | R$ 22.500 | +45 dias | 🟡 Pending |
| 4 | INV-004 | Alpha Imports | R$ 5.200 | +10 dias | 💰 Funded |
| 5 | INV-005 | Beta Corp | R$ 3.100 | +20 dias | ❌ Rejected |

---

## 💡 Regras de Elegibilidade para Antecipação

Uma fatura pode ser antecipada se:
1. ✅ Status = **Approved**
2. ✅ Vencimento > **5 dias** a partir de hoje
3. ✅ Antecipação ainda **não foi solicitada**

### Cálculo da Taxa
- Taxa base: **1,5% ao mês**
- Proporcional aos dias antecipados: `taxa_diária = 1,5% / 30`
- Taxa total: `taxa_diária × dias_antecipados`
- Valor líquido: `valor_original - (valor_original × taxa_total)`

**Exemplo:** R$ 15.000 com 30 dias de antecipação
- Taxa = `(1,5% / 30) × 30 = 1,5%`
- Desconto = R$ 225,00
- **Líquido = R$ 14.775,00**

---

## 🎨 Funcionalidades do Frontend

- **Cards de resumo** com contagem por status e valor total
- **Tabela de faturas** com busca por número/fornecedor e filtro por status
- **Modal de detalhes** com verificação de elegibilidade em tempo real
- **Fluxo de antecipação** com confirmação antes de enviar
- **Feedback visual** com snackbar de sucesso/erro
- **Atualização automática** da tabela após solicitar antecipação
- **Interceptor HTTP** que injeta header de autorização mock
- **Loading states** em todas as operações assíncronas

---

## 🛠️ Troubleshooting

**CORS error no frontend?**
→ Verifique se o backend está rodando na porta 8000.
→ O CORS já está liberado para `localhost:4200` nas settings.

**`ng` não reconhecido?**
```bash
npm install -g @angular/cli
```

**Porta 8000 em uso?**
```bash
python manage.py runserver 8080
# E atualize baseUrl em invoice.service.ts para :8080
```
