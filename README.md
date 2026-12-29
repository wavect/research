# Wavect Research

[Wavect GmbH](https://wavect.io/) publishes original research here. Each study explains what we tested, shares the evidence and describes where the result stops applying.

## Studies

| Question and report | Finding | Run the experiment |
| --- | --- | --- |
| [Is 180 days enough for six months of AI logs?](studies/ai-log-retention/README.md) | Across 146,097 start dates, six calendar months spanned 181–184 days. Starting the clock at the beginning of a monthly partition made even a 184-day policy expire up to 29 days early in a separate simulation. | [Open in Colab](https://colab.research.google.com/drive/1I9IRa2J7i1p65nrwSx60Pms0akLfk01_) |
| [Can a RAG assistant return protected content after a successful access check?](studies/rag-revocation/README.md) | A synthetic cache denied access at second 0 and exposed content at second 15. Five-second polling missed a two-second exposure in three of five possible integer alignments. | [Open in Colab](https://colab.research.google.com/drive/1oPVRQSfpSmbtn7WSQ54eF6OTWh85SDeD) |
| [Can ERP migration totals match while invoices are wrong?](studies/erp-open-items/README.md) | Of 720 ways to assign six balances, three preserved both customer totals and portfolio aging totals. Two of those three put balances on the wrong invoices. | [Open in Colab](https://colab.research.google.com/drive/1c6xi9ru1P9DQLZRU3oWaKrJ6Hfqyaq0p) |

These three studies use constructed examples. Their counts describe the cases tested. They cannot estimate how often a failure occurs in production.

## Reproduce the results

Read any report directly on GitHub. To experiment, open its Colab link and choose **Runtime → Run all**. Change one input and run the cells again. Use synthetic data with hosted notebooks and keep company records in an approved private environment.

To verify the published results locally, use Python 3.10 or later. No package installation, API keys or GPU are needed.

```sh
git clone https://github.com/wavect/research.git
cd research
python3 verify.py
```

[The verifier](verify.py) executes the three bundled notebooks in temporary directories, compares printed results and JSON with the published copies, and checks the accompanying CSV files. Review code before running it, especially in a fork.

## Cite a finding

Cite the individual report, its version and the assumptions that matter to the result. For example, “Wavect GmbH (2026), [Can a RAG permission test miss stale access?](https://github.com/wavect/research/blob/v1.0.0/studies/rag-revocation/README.md), version 1.0, integer polling offsets.” For a modified run, include the inputs you changed.

[Versioned collection](https://github.com/wavect/research/releases/tag/v1.0.0) · [Citation metadata](CITATION.cff) · [Report a correction](https://github.com/wavect/research/issues)

Please include the study, version, expected result and a small synthetic example when reporting a discrepancy. Keep private records and credentials out of public issues.
