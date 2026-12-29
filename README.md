# Wavect Research

[Wavect GmbH](https://wavect.io/) publishes original research with the data and code behind each finding. Read the reports here or change the inputs in Google Colab.

[New studies](#new-studies) · [AI evaluation and operations](#ai-evaluation-and-operations) · [Software maintenance and cloud migration](#software-maintenance-and-cloud-migration) · [Data governance and financial systems](#data-governance-and-financial-systems)

## New studies

| Study | Evidence | Finding | Run |
| --- | --- | --- | --- |
| [Can EU AI Act search handle everyday language?](studies/ai-act-retrieval/README.md) | 120 bilingual test queries | Word search found the target in the top three for 56/60 formal queries and 16/60 everyday queries. | [Colab](https://colab.research.google.com/drive/1LGjdIRLCd_CW0SObEVLYOoxuKYaWrAli) |
| [Does enlarging a scan improve amount OCR?](studies/ocr-amounts/README.md) | 4,480 Tesseract reads | On 384 synthetic fields, bicubic enlargement cut accepted errors from 18 to one but more than tripled their combined absolute size. | [Colab](https://colab.research.google.com/drive/1wZRwIbuJqkIijNy1a6gMXhZJtVrpDR-D) |
| [How many status incidents can polling miss?](studies/status-polling/README.md) | 100 public records | 14 of 99 resolved records had only a resolution update. Even minute polling missed those 14 in a replay. | [Colab](https://colab.research.google.com/drive/1LBDeR_Q3BRhwOBe9upUsj3aXnwrTQMua) |

## AI evaluation and operations

| Study | Evidence | Finding | Run |
| --- | --- | --- | --- |
| [How many distinct cases should an AI evaluation cover?](studies/eval-coverage/README.md) | Exact probabilities | For five deterministic defects in 1,000 cases, 450 distinct random draws give at least a 95% chance of finding one. | [Colab](https://colab.research.google.com/drive/1_9jnPDTfsGm1jRg7lyYqAs2NaRLEZL5-) |
| [How many reviewers does an AI queue need?](studies/review-queue/README.md) | 72 schedules | With the same 120 cases and two reviewers, p95 completion time ranged from 6 to 114 minutes. | [Colab](https://colab.research.google.com/drive/14dqPLYXyWDur6dXFZuVRhLaMkNmEKaE-) |
| [When does retrying an AI agent action cause duplicates?](studies/agent-retry/README.md) | 1,080 decisions | A lookup before retry still produced duplicates in 27 of 270 timeout scenarios. | [Colab](https://colab.research.google.com/drive/10OHvWRCl7AjIa-BYDI5YOWZAjGEAbYVT) |
| [How should RAG handle retroactive policy changes?](studies/rag-policy-dates/README.md) | 78 date pairs | Truncating to three visible revisions before filtering missed 144 of 624 policy answers. | [Colab](https://colab.research.google.com/drive/1BXUknYCE4SH4GsUqQ3m2tbUeQBxKlQnh) |
| [Can a RAG access test miss a disclosure?](studies/rag-revocation/README.md) | Synthetic traces | Five-second polling missed a two-second exposure in three of five integer alignments. | [Colab](https://colab.research.google.com/drive/1oPVRQSfpSmbtn7WSQ54eF6OTWh85SDeD) |

## Software maintenance and cloud migration

| Study | Evidence | Finding | Run |
| --- | --- | --- | --- |
| [Which Python packages lack matching prebuilt wheels?](studies/python-wheel-coverage/README.md) | PyPI files | For CPython 3.14 the March 2026 panel covered 12/12 packages on Windows x64 and 10/12 on Windows ARM64. | [Colab](https://colab.research.google.com/drive/1dI5h28Tnce7et0J0Dgpl4MVZdV6w9lmH) |
| [What does a name-only npm diff miss?](studies/npm-inventory-diff/README.md) | Two lockfiles | 83 retained package names accounted for 167 version-pair additions and removals. | [Colab](https://colab.research.google.com/drive/1B0v5L2SeywnCJBroEoXPUwcyqYZ1k8CY) |
| [How long will a cloud exit freeze writes?](studies/cloud-exit/README.md) | 108 scenarios | The same one-day outage led to 45 or 365 minutes of downtime depending on when it hit. | [Colab](https://colab.research.google.com/drive/1UYSFixTm8e9AEXX2j25lP1gbRqLdig9o) |
| [Can a daily backup leave a 47-hour gap?](studies/backup-dst/README.md) | Time-zone replay | At 02:30 in Vienna, skipping nonexistent local times produced six 47-hour gaps in six years. | [Colab](https://colab.research.google.com/drive/1t94M0uHu4xzlWeiPuZfDBfcQCQIBER1M) |

## Data governance and financial systems

| Study | Evidence | Finding | Run |
| --- | --- | --- | --- |
| [Can deletion replay erase the wrong account?](studies/restore-erasure/README.md) | SQLite restore | Deleting by external ID removed valid records in six of eight constructed states. | [Colab](https://colab.research.google.com/drive/1UVAUR-0WxaYjQbxCA86RwpfNDwMj4PnT) |
| [Is 180 days enough for six months of AI logs?](studies/ai-log-retention/README.md) | 146,097 dates | Six months spanned 181–184 days. Starting the expiry clock at partition creation could erase a log 29 days early. | [Colab](https://colab.research.google.com/drive/1I9IRa2J7i1p65nrwSx60Pms0akLfk01_) |
| [Can invoice OCR pass the totals with wrong items?](studies/invoice-ocr-checks/README.md) | 103 swap operations | Seventeen incorrect swaps survived both subtotal and multiplication checks. | [Colab](https://colab.research.google.com/drive/1DGg1qK4Tl6s7XKpRZXK__uFRziPzgxTZ) |
| [Can ERP totals match while invoices are wrong?](studies/erp-open-items/README.md) | 720 assignments | Two wrong assignments preserved both customer balances and portfolio aging totals. | [Colab](https://colab.research.google.com/drive/1c6xi9ru1P9DQLZRU3oWaKrJ6Hfqyaq0p) |

## How to read the evidence

The new studies use authored questions against official EU texts, OCR runs on synthetic images and a replay of public incident histories. The Python and npm studies use public release metadata. The backup schedule study replays historical time-zone rules. The remaining studies use constructed examples or mathematical models. Their counts describe the inputs we tested and cannot establish how common a failure is in production.

Each report gives the assumptions, method, results and limits. [Download the catalog](catalog.json) for a machine-readable list of reports, notebooks and run links.

## Reproduce the results

In Colab, select **Runtime → Run all**. Change one input and rerun. Use public or synthetic inputs with hosted notebooks and keep company records in an approved environment.

For a local check, use Python 3.10 or later with IANA time-zone data. If your system lacks those time zones, install the Python package `tzdata`. The verifier needs no API keys, model downloads or network calls.

```sh
git clone https://github.com/wavect/research.git
cd research
python3 verify.py
```

To test just one study, run `python3 verify.py rag-policy-dates`. [The verifier](verify.py) executes the bundled code cells in temporary directories, checks saved output and compares the evidence files. Read the code before running it, especially in a fork. Temporary directories do not isolate untrusted code.

For a second calculation using only the CSVs, run `python3 crosscheck.py`. It checks every polling offset, reconstructs numeric formats for all OCR rules and scores the top-three and split retrieval results from candidate IDs. The [checks](crosscheck.py) run offline. Each new study also includes a separate collector for rebuilding or refreshing the input.

## Cite a finding

Cite the individual study and include the assumptions that matter to the result. For example, “Wavect GmbH (2026), [Can a daily backup leave a 47-hour gap in Vienna?](https://github.com/wavect/research/blob/v1.1.0/studies/backup-dst/README.md), version 1.0, 02:30 local schedule with nonexistent times skipped.” For a modified run, include the changed inputs.

[Versioned collection](https://github.com/wavect/research/releases/tag/v1.2.0) · [Citation metadata](CITATION.cff) · [Report a correction](https://github.com/wavect/research/issues)

Please include the study, version, expected result and a small synthetic example when reporting a discrepancy. Keep private records and credentials out of public issues.
