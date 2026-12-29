# Can invoice OCR pass every total while assigning costs to the wrong item?

**Yes. In 103 effective two-line swap operations, every invoice subtotal still matched. Checking quantity times unit price rejected 86 operations but missed 17. In this example an independent price check by purchase-order line caught all 17 remaining errors.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · 103 swap operations

[Run in Google Colab](https://colab.research.google.com/drive/1DGg1qK4Tl6s7XKpRZXK__uFRziPzgxTZ) · [Notebook](invoice-ocr-checks.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv)

## A €240 example with no arithmetic error

Line 03 has eight seats at €30. Line 04 has one setup at €240. Both net amounts are €240. Exchange only the quantities and unit prices. The system now bills one €240 seat and eight €30 setups. Each multiplication still works, both line totals stay fixed and the invoice still totals €1,180.

If a workflow routes invoices to review only when amounts disagree, the review queue never sees this example. Check the relationship between the order line and the extracted quantity, unit, price and item identity separately from [model confidence](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-accuracy-confidence).

## How were errors constructed?

The six-line input uses integer cents with no tax, discounts or rounding. We held the item and line key fixed, chose each of the 15 line pairs and swapped one of seven nonempty subsets of quantity, price and net. Two of 105 operations changed nothing because fields were equal. The CSV contains the remaining 103 operations. Some operations produce identical output, so the unit of analysis is a swap operation.

| Gate | Incorrect operations accepted |
| --- | ---: |
| Header subtotal | 103 |
| Subtotal and all multiplications | 17 |
| Above plus independently known line prices | 0 |

Mask bits 1, 2 and 4 identify the selected quantity, price and net columns. In a separate stress test we reassigned all six complete numeric triples in all 720 possible ways. Every assignment passed arithmetic. Only one preserved the correct line bindings.

## How to use this as a regression fixture

Replace the example product rows with six synthetic purchase-order lines from your own workflow. Keep unique product keys and six distinct numeric triples for the permutation test. In the example we use the source as an independent reference. In production, join against a trusted purchase order or approved exception, preserving order-line identity even when the vendor repeats an item.

Prices here are unique. Repeated prices, units of measure, partial deliveries, tolerances, tax and approved changes need separate checks. The experiment injects extraction errors after OCR. It cannot estimate a vendor’s error rate, expected savings or the prevalence of swaps in real invoices.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py invoice-ocr-checks` from the repository root.

Wavect GmbH (2026). [*Can invoice OCR pass every total while assigning costs to the wrong item?*](https://github.com/wavect/research/blob/v1.1.0/studies/invoice-ocr-checks/README.md) Version 1.0. Include the input assumptions with the result.

[Invoice OCR exception handling](https://wavect.io/blog/odoo-invoice-ocr-ai-exception-workflow/) · [All studies](../../README.md)
