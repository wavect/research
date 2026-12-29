# How should RAG answer a policy question after a retroactive correction?

**An effective-date filter alone selected a correction that had not yet been published in eight of 624 constructed cases. Limiting retrieval to the three newest visible revisions before filtering missed 144 valid answers. Checking both dates across the complete revision set matched the answer key in all 624 cases.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · 78 date pairs

[Run in Google Colab](https://colab.research.google.com/drive/1BXUknYCE4SH4GsUqQ3m2tbUeQBxKlQnh) · [Notebook](rag-policy-dates.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv)

## Which answer was right on 20 July?

A fictional travel allowance rises from €90 to €105 effective 1 July. A correction published on 15 August changes the July allowance to €100 retroactively. A reviewer asking what staff could have known on 20 July needs €105. A reviewer recomputing that same July trip with information available on 20 August needs €100.

| Revision | Published | Applies from | First excluded day |
| --- | --- | --- | --- |
| Initial | 10 Dec 2024 | 1 Jan 2025 | 1 Jul 2025 |
| Announced | 1 May 2025 | 1 Jul 2025 | 1 Nov 2025 |
| Corrected, supersedes announcement | 15 Aug 2025 | 1 Jul 2025 | 1 Nov 2025 |
| Renewal | 1 Oct 2025 | 1 Dec 2025 | 1 Jan 2026 |

November deliberately has no applicable rule. The correct response is to abstain even though a December revision is already available.

## What was measured?

We paired the 20th of each target month in 2025 with the 20th of every same or later month that year. The 78 date pairs were applied to four topics in English and German. These eight examples share a timeline. They repeat one temporal test with different values. The effective number of distinct date pairs is 78.

| Selection rule | Correct decisions | Other outcomes |
| --- | ---: | --- |
| Newest visible | 136 | 472 wrong versions, 16 answers in the gap |
| Effective only, full archive | 616 | 8 premature corrections |
| Visible top 1 then effective | 152 | 472 missed answers |
| Visible top 2 then effective | 384 | 240 missed answers |
| Visible top 3 then effective | 480 | 144 missed answers |
| Both dates and explicit supersession | 624 | 0 in this fixture |

Each row in the output records the expected revision, chosen revision, returned value and outcome. Candidate order is publication recency within a known topic and language. The separate answer key encodes month rules independently of the ranker. See [retrieval filtering and candidate limits](https://learn.microsoft.com/en-us/azure/search/vector-search-filters) for the broader ordering problem.

## What should a production trace preserve?

Log the date the question concerns, the knowledge cutoff, candidate revision IDs, effective intervals and supersession edges. Check whether a version was available to the system at the time, including ingestion delay and permissions. If two active revisions conflict without a resolution rule, abstain and request review.

Try the correction boundary in the final cell, then add an overlapping revision with no supersession edge. The selector handles the single direct correction in this fixture. It does not resolve arbitrary version graphs. This is a metadata test with the correct topic and language provided. It evaluates neither vector recall nor a language model.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py rag-policy-dates` from the repository root.

Wavect GmbH (2026). [*How should RAG answer a policy question after a retroactive correction?*](https://github.com/wavect/research/blob/v1.1.0/studies/rag-policy-dates/README.md) Version 1.0. Include the input assumptions with the result.

[Production RAG readiness](https://wavect.io/blog/rag-production-readiness-checklist-eu/) · [All studies](../../README.md)
