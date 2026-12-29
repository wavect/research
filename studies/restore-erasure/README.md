# Can replaying a deletion after backup restore erase the wrong account?

**Yes. In eight SQLite restore scenarios, deleting by external ID alone removed valid records in six. Adding tenant scope still removed a successor account in four. Repeating the operation twice produced the same result each time, including the incorrect outcomes.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · SQLite restore

[Run in Google Colab](https://colab.research.google.com/drive/1UVAUR-0WxaYjQbxCA86RwpfNDwMj4PnT) · [Notebook](restore-erasure.ipynb) · [Results CSV](results.csv)

## Why a repeatable cleanup can still be wrong

Tenant A used account number 42. A recorded decision applies to the first generation of that account. The reconstructed system may also contain a later account using 42, tenant B’s independent account 42 and a search copy of every record. These three binary choices produce eight initial states.

The experiment creates a fresh in-memory SQLite table for each policy and state. A separate expected set contains every record except the old A/42 generation. We compare rows in both directions after one and two passes.

| Replay rule | Exact outcomes out of eight | Failure |
| --- | ---: | --- |
| Skip replay | 0 | All states retain the old record |
| Match external ID | 2 | Six states lose legitimate rows |
| Match tenant and ID | 4 | Four states lose the successor |
| Match full identity only in primary storage | 4 | Four states leave a search copy |
| Match tenant, ID and generation across both stores | 8 | All modeled rows agree |

In the largest example, a global delete removes four valid rows. Restricting the task to the correct generation in the primary store still leaves one unwanted search row. A job that reports only the number of deleted rows cannot distinguish these failures.

## What should the restore team verify?

Change the reuse and tenant flags in the final calculation. In an isolated recovery environment, mirror the exercise with synthetic identities, keep outgoing integrations disabled, verify a separately protected decision log, and check both residual records and wrongly removed records before reopening access. An immutable unique subject identifier can serve the same purpose as the generation field in this example.

This test assumes one valid prior decision and a complete manifest. It does not decide whether a request should be granted, which data may be retained, or when backup media must expire. It omits linked records, legal holds, races and rebuilds from stale replicas. Review those separately with the responsible privacy team.

See [GDPR Article 17](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) for the EU legal context. The UK ICO discusses [backup copies in its UK guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/). Jurisdiction and exceptions matter.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py restore-erasure` from the repository root.

Wavect GmbH (2026). [*Can replaying a deletion after backup restore erase the wrong account?*](https://github.com/wavect/research/blob/v1.1.0/studies/restore-erasure/README.md) Version 1.0. Include the input assumptions with the result.

[Data engineering](https://wavect.io/services/data-engineering/) · [All studies](../../README.md)
