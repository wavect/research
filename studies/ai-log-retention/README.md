# Is 180 days enough for six months of EU AI Act logs?

**A fixed 180-day expiry falls short for every one of the 146,097 dates in our calendar test.** Six months span 181 to 184 days when the calculation keeps the day of the month or uses the last available day. In a separate storage simulation, a 184-day policy could still remove a record 29 days early.

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1I9IRa2J7i1p65nrwSx60Pms0akLfk01_) · [Notebook](ai-log-retention.ipynb) · [Daily schedule CSV](schedules.csv) · [Review JSON](retention-review.json)

## Why did a 184-day policy expire early?

Consider an event recorded on **31 March 2024** and received three days later. The six-month reference is **30 September 2024**. The storage job removes eligible data every Monday. Changing just the timestamp from which the job measures age gives three outcomes.

| Clock starts at | Start date | First eligible Monday | Difference from reference |
| --- | --- | --- | ---: |
| Beginning of the monthly partition | 1 March | 2 September | 28 days early |
| Event | 31 March | 7 October | 7 days later |
| Ingestion | 3 April | 7 October | 7 days later |

A partition can be much older than its youngest record. In this example the clock starts 30 days before the event. Waiting for the next scheduled cleanup absorbs only part of that difference. To reproduce the worst case in the four-year window, change `example` to `"2025-03-30"`.

## How many dates are affected?

We added six months in one step to every date from 1 January 2000 through 31 December 2399. The 400 years cover one Gregorian leap-year cycle. Each start date has equal weight. For example, 31 August 2023 maps to 29 February 2024. The same day in August 2099 maps to 28 February 2100.

| Days until reference | Number of start dates |
| ---: | ---: |
| 181 | 36,966 |
| 182 | 30,414 |
| 183 | 31,020 |
| 184 | 47,697 |

A 183-day time to live (TTL) misses the reference on 47,697 start dates, or 32.65%. This first experiment compares dates directly, before any weekly cleanup or ingestion delay.

The second experiment evaluates all 1,461 event dates in 2024–2027 with a 184-day TTL, three days of ingestion delay and a Monday cleanup. The job waits until both receipt and eligibility. We also flag sweeps more than 190 days after the event to show the cost of retaining data longer. That upper threshold is fictional.

| Clock | Before the six-month reference | Beyond the 190-day review threshold |
| --- | ---: | ---: |
| Event | 0 | 0 |
| Ingestion | 0 | 626 |
| Monthly partition | 1,195 | 0 |

In the [4,383-row CSV](schedules.csv), filter `gap_days` below zero for early sweeps. Filter `beyond_review_days` above zero for the separate upper-bound check. The model uses UTC dates, one recoverable copy and a fixed weekly sweep. A different run schedule can change these counts.

## What should an engineering review check?

1. Identify the timestamp used by each store, including archives, partitions and backups. Compare it with the event time on the youngest record in a partition.
2. Replay month-end and leap-day cases in an isolated store. Record when a reviewer first loses access, when recovery becomes impossible and when deletion completes.
3. Restore a known manifest of event IDs. Our example expects E01, E02, E03 and restores E01, E03, E03. The oldest record and row count both match. One event is missing and another appears twice.

## Which law does this model help investigate?

For high-risk AI systems, [Article 12](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12) addresses automatic event recording. [Article 19](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-19) covers providers and [Article 26(6)](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26) covers deployers. The retention provisions concern automatically generated logs within each party’s control. They tie retention to purpose and specify a six-month minimum subject to applicable law, including data protection rules.

This experiment cannot set a legal deletion date. Review scope, application dates, sector provisions, legal holds, [time-period rules](https://eur-lex.europa.eu/eli/reg/1971/1182/oj/eng) and [GDPR Article 5](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) separately. Time of day, local clock changes and holidays are outside the calculation. A storage setting alone cannot establish compliance.

A [public implementation issue](https://github.com/esploro-group/regulus/issues/27) documents the 180-day assumption. The calendar counts and cleanup simulation here come from the linked Wavect notebook.

[Technical readiness guide](https://wavect.io/services/eu-ai-act-compliance/) · [Cite this version](https://github.com/wavect/research/blob/v1.0.0/studies/ai-log-retention/README.md) · [All studies](../../README.md)
