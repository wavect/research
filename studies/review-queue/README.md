# How many reviewers does an AI exception queue need before closing time?

**With two reviewers and 120 six-minute cases, the 95th percentile completion time ranged from 6 to 114 minutes as arrival timing changed. The workload stayed at 12 staff-hours against 16 scheduled hours. One arrival pattern left 20 cases unfinished at closing.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · 72 schedules

[Run in Google Colab](https://colab.research.google.com/drive/14dqPLYXyWDur6dXFZuVRhLaMkNmEKaE-) · [Notebook](review-queue.ipynb) · [Results CSV](results.csv)

## Why a 75% workload can still miss a deadline

The team works from 09:00 to 17:00. Cases enter one first-in, first-out queue. Each available reviewer starts the next case immediately. We track arrival to completion, including review time. Two decisions matter independently. Can 95% of items finish within an hour? Can every item finish by 17:00?

| Arrival pattern | p95 minutes | Over 60 minutes | Open at 17:00 | Last completion |
| --- | ---: | ---: | ---: | --- |
| One case every four minutes | 6 | 0 | 1 | 17:02 |
| 40 cases each at 09:00, noon and 15:00 | 114 | 60 | 0 | 17:00 |
| 90 spaced cases then 30 at 16:30 | 72 | 10 | 20 | 18:00 |

The smooth schedule has a mathematical limit. Its last case arrives at 16:56, leaving four minutes for six minutes of work. More staff cannot solve that cutoff. With the late batch, one reviewer can finish five cases before closing. Six reviewers for the final half-hour clear the batch, including the two already on duty.

## How we simulated the queue

A priority queue stores the next free minute for each reviewer. The next completion equals the later of arrival and earliest availability, plus service time. We tested one through eight reviewers and four-, six- and eight-minute service times across the three patterns. The CSV includes all 72 schedules. The 95th percentile is the 114th shortest elapsed time out of 120. An item finishing exactly at 17:00 counts as closed.

## What to measure in a pilot

Substitute sanitized arrival offsets from a representative day. Change the additional reviewers available at minute 450 in the last cell. Compare an intake cutoff, a short overlap shift and a full extra shift against the same targets. Do not send sensitive documents into a public notebook.

The simulation uses deterministic service, identical skills, no breaks and no rework. Work continues past closing to measure spillover. For an actual staffing plan, replay several peak days with variable durations, escalations and absence. [AWS guidance on queue limits](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp04.html) discusses why delayed work matters. The staffing results here are from a synthetic day.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py review-queue` from the repository root.

Wavect GmbH (2026). [*How many reviewers does an AI exception queue need before closing time?*](https://github.com/wavect/research/blob/v1.1.0/studies/review-queue/README.md) Version 1.0. Include the input assumptions with the result.

[AI service levels](https://wavect.io/blog/ai-agent-sla-template/) · [All studies](../../README.md)
