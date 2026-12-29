# Can ERP migration totals match while invoices are wrong?

**Yes. Two incorrect assignments of six open balances preserved every customer total and every portfolio aging total.** In one case, €20 moved between invoices while the overall balance stayed at €210. A collections team could chase the wrong amounts even though both reports agreed.

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1c6xi9ru1P9DQLZRU3oWaKrJ6Hfqyaq0p) · [Notebook](erp-open-items.ipynb) · [All 720 assignments](assignments.csv) · [Review JSON](open-items-review.json)

## Which invoices changed?

Each cell below holds one invoice. Customer A has invoices 001–003 and B has 004–006. The values are unpaid balances in euros. Due dates and customer identities stay fixed.

| Customer | Current | 1–30 days late | 31+ days late | Total |
| --- | ---: | ---: | ---: | ---: |
| A before | 10 | 40 | 50 | 100 |
| A after | 20 | 30 | 50 | 100 |
| B before | 20 | 30 | 60 | 110 |
| B after | 10 | 40 | 60 | 110 |
| Portfolio before and after | 30 | 70 | 110 | 210 |

Invoices 001 and 005 each gained €10. Invoices 002 and 004 each lost €10. The sum of absolute differences is €40. The amount reallocated is €20 because the increases and decreases balance in this closed, single-currency example. That shortcut fails if transactions are missing or currencies differ.

## How many wrong assignments survive each control?

We permuted the distinct amounts 10, 40, 50, 20, 30 and 60 across the six fixed positions. This gives 6 × 5 × 4 × 3 × 2 × 1 = 720 assignments. Exactly one is the source. These counts describe the constructed example, not the prevalence of real migration defects.

| Control | Assignments accepted | Incorrect assignments accepted |
| --- | ---: | ---: |
| Portfolio balance | 720 | 719 |
| Each customer balance | 108 | 107 |
| Each customer balance and each portfolio aging band | 3 | 2 |
| Each invoice balance | 1 | 0 |

Filter [assignments.csv](assignments.csv) to `customer_totals = 1`, `aging_totals = 1` and `invoice_match = 0` to see both counterexamples. A customer-by-age cross-tab catches the illustrated swap because each cell contains one document. Swapping balances between two invoices in the same cell defeats that stronger check too.

## How do I reconcile exports before cutover?

The second experiment uses two eight-item files. Download [before.csv](before.csv) and [after.csv](after.csv). The first six rows reproduce the €20 reallocation. We added a USD invoice carried in EUR and a JPY credit note. The USD invoice retains the same transaction amount but loses one euro cent of book value. The [exception report](open-items-review.json) identifies five changed documents.

1. Agree on a posting cutoff, time zone and sign convention. Freeze both snapshots at the same business instant. The example uses 30 June 2026 and treats items due that day as current.
2. Preserve the source key across entity, document type, document ID and installment. Read IDs as text to preserve leading zeros. Resolve splits or merges through an independently reviewed mapping before matching.
3. Compare signed remaining balances in integer minor units. Keep the transaction currency and company ledger separate. The sample uses EUR and USD cents and whole JPY. A valuation difference can appear in the portfolio, customer and aging views of the same ledger. Count that discrepancy once.
4. In a private copy, replace the two example CSV strings and run the comparison. Review every missing key, extra key and field change with finance. A one-cent adjustment to invoice 007 leaves four EUR invoices wrong.

## What does a clean result leave open?

If both extracts omit the same invoice, this test cannot detect it. Tie the source to an independent subledger control and the general ledger. Verify allocation histories and rehearse a partial payment, reversal and credit note in an isolated target. Equal residuals can hide different payment histories.

[Odoo’s payments documentation](https://www.odoo.com/documentation/19.0/applications/finance/accounting/payments.html) and [multi-currency guide](https://www.odoo.com/documentation/19.0/applications/finance/accounting/get_started/multi_currency.html) explain the accounting context. The sample CSV format is a normalized comparison format. Use the target ERP’s own templates for imports.

[Migration acceptance guide](https://wavect.io/blog/odoo-migration-acceptance-reconciliation/) · [Cite this version](https://github.com/wavect/research/blob/v1.0.0/studies/erp-open-items/README.md) · [All studies](../../README.md)
