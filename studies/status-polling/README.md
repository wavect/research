# How many incidents can a status page poller miss?

**Fourteen of 99 resolved records in two public status feeds contained only a resolution update. In a timestamp replay, polling for open incidents every minute caught all 85 recorded open windows but could never recover those 14 records.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1LBDeR_Q3BRhwOBe9upUsj3aXnwrTQMua) · [Notebook](status-polling.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv) · [Collection code](collect.py)

## Two ways an incident can disappear from a dashboard

A poll can fall between updates. A different problem occurs when the history contains no open update at all. For example, [Cloudflare record kxgowb1vekx6](https://www.cloudflarestatus.com/incidents/kxgowb1vekx6) reports a start at 17:35 UTC on 28 December 2026 and a resolution at 18:10. Its record and single resolved update were created at 18:25:50 UTC. Simulating polls across the reported 35 minutes would invent a chance to see it as open.

We captured the 50 records returned by each public incidents feed on 29 December 2026. Creation dates ran from 30 October to 22 December for [GitHub](https://www.githubstatus.com/api) and 4 to 28 December for [Cloudflare](https://www.cloudflarestatus.com/api). One unresolved record was excluded from the closed cohort. Three of the 50 closed GitHub records and 11 of the 49 closed Cloudflare records had only a resolution update. The feeds cover different time spans, products and reporting practices. These counts cannot rank vendor reliability.

## What does faster polling buy?

| Interval | Polls per day per feed | Windows hit across possible offsets / 85 | Mean hit | Hit on UTC boundaries | Closed records missed on UTC boundaries / 99 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 minute | 1,440 | 85–85 | 85.00 | 85 | 14 |
| 5 minutes | 288 | 84–85 | 84.81 | 85 | 14 |
| 15 minutes | 96 | 81–84 | 82.53 | 83 | 16 |
| 30 minutes | 48 | 74–79 | 76.71 | 77 | 22 |
| 60 minutes | 24 | 59–70 | 64.07 | 61 | 38 |

At 15 minutes on UTC boundaries, **two** misses came from timing and **14** from missing open updates. Five times as many requests at one minute as at five minutes bought no extra hits at offset zero. Detection latency is a separate reason to poll sooner.

## Replay design

Use the creation timestamp of the first investigating, identified or monitoring update as the start and the creation of the resolved update as the exclusive end. This is a proxy for an open window. We did not observe actual endpoint visibility at those instants. For each period P in seconds, the poller runs at one fixed offset from Unix epoch boundaries. We test every whole-second offset from zero through P − 1 and count each incident at most once.

## How to read the output

The range describes the worst and best single schedules over the whole sample. The mean gives each possible fixed offset equal weight. The **guaranteed** column counts individual windows that every offset catches under this model. At 15 minutes the worst schedule sees 81, yet only 79 particular windows are seen by every schedule. Different schedules miss different records.

Excluding all records marked with impact level “none” leaves 93 closed records, nine resolution-only and 84 with a window. Even in that sensitivity check, a minute poller misses nine. Eleven records in the full sample have a reported resolution earlier than the record creation time. Keep event time and record time in separate fields.

## Design a reconciliation check

1. Keep the low-latency path for open incidents. Persist the provider, incident ID, update time and your own first-seen timestamp.
2. Fetch recent history separately, including resolved records. Upsert by provider and ID. Overlap successive reads and compare retained IDs. If the history window rotates completely between reads, flag a possible gap and look for another archive.
3. Classify newly discovered resolved records separately from live pages. Measure how long it took to learn about them using your own observations. Maintain independent service probes for customer impact.
4. Test three cases before deployment. An open incident closes between polls, a record first appears resolved, and an older incident receives a correction. The history path should preserve all three without generating duplicate live alerts.

**Reproduction.** The notebook embeds the timestamp extract. Run `python collect.py > latest.csv` in the study folder to collect a different rolling panel from each provider's `/api/v2/incidents.json`. To replay saved responses, pass the GitHub JSON path and then the Cloudflare JSON path. Revisit the sample-size assertions for new panels and split reopened incidents into multiple windows before extending the method.

**Limits.** Edited history, caching, network failures, clock drift, API pagination, scheduled maintenance and actual notification delivery are outside the replay. A missing open update in this extract cannot prove that no live notification occurred. The sample measures potential coverage of retained timestamp histories. It cannot estimate outage prevalence, SLA compliance or future alert coverage.

## Cite this study

Wavect GmbH (2026). [How many incidents can a status page poller miss?](https://github.com/wavect/research/blob/v1.2.0/studies/status-polling/README.md) Version 1.0 in Wavect Research 1.2.0. Include the sample and measurement limits when quoting results.

[All studies](../../README.md) · [Independent CSV checks](../../crosscheck.py) · [Wavect’s platform engineering work](https://wavect.io/services/devops-platform-engineering/)
