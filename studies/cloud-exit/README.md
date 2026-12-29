# How much downtime does a cloud exit need when data keeps changing?

**In a 30 TB rehearsal with 40 GB of new transfer work per hour, losing day seven still allowed a 45-minute cutover. Losing day fourteen left 960 GB to copy and stretched the freeze to 365 minutes. The two outages lasted equally long.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · 108 scenarios

[Run in Google Colab](https://colab.research.google.com/drive/1UYSFixTm8e9AEXX2j25lP1gbRqLdig9o) · [Notebook](cloud-exit.ipynb) · [Results CSV](results.csv)

## Why a bandwidth calculator can miss the deadline

A 14-day live copy starts with 30,000 decimal GB. Each hour adds 40 GB, then the job transfers up to 180 GB subject to a 3,600 GB daily ceiling. An unused allowance expires at midnight. At the next midnight after day fourteen, writes stop, the daily allowance resets and the team needs 45 minutes for validation.

The seventh-day outage can be absorbed by later capacity. On the final day no live hours remain. The freeze then requires 960 ÷ 180 hours of transfer plus 45 minutes of validation. The 180-minute change window allows only 405 GB of backlog at this speed.

## Which constraint deserves investment?

At a 3,000 GB daily ceiling and 40 GB/hour of churn, raising throughput from 150 to 240 GB/hour leaves the same 1,440 GB backlog without an outage. Raising the ceiling to 3,600 GB at the original 150 GB/hour clears it. Check the contract, export API and destination ingestion limit before paying for a faster link.

We crossed three churn rates, four transfer rates and three daily caps. Of 36 configurations, 24 met the window without an outage, 20 with an outage on day seven, and three with an outage on day fourteen. These counts compare scenarios with equal weight. They do not predict outage odds.

## How to rehearse a switch

Replace the seed, days, cleanup time and window in the scenario cell. Use observed payload throughput after throttling. Measure new transfer work after compression and deduplication. Repeated changes to the same block may coalesce. Test final export, reconciliation and rollback as separate steps.

In the CSV, outage indices −1, 6 and 13 mean no outage, day seven and day fourteen. A blank freeze duration means the backlog exceeds a fresh day’s allowance. The model rejects those cases for this three-hour window and does not estimate multi-day freezes. It assumes constant churn, no outage during the freeze and integer GB/hour rates.

The [European Commission’s Data Act overview](https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained) gives context for switching data processing services. The example uses a fictional project window and cannot determine regulatory or contractual deadlines. [AWS migration guidance](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_BestPractices.html) provides operational context for replication and cutover.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py cloud-exit` from the repository root.

Wavect GmbH (2026). [*How much downtime does a cloud exit need when data keeps changing?*](https://github.com/wavect/research/blob/v1.1.0/studies/cloud-exit/README.md) Version 1.0. Include the input assumptions with the result.

[Cloud migration planning](https://wavect.io/services/cloud-migration/) · [All studies](../../README.md)
