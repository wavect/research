# Can a daily backup leave a 47-hour gap in Vienna?

**A 02:30 daily schedule in Europe/Vienna produced six 47-hour gaps between 2020 and 2025 when nonexistent local times were skipped. Moving it to 03:30 eliminated those missed starts but still left six 25-hour intervals. A daily calendar rule alone cannot guarantee a 24-hour recovery point objective.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · Time-zone replay

[Run in Google Colab](https://colab.research.google.com/drive/1t94M0uHu4xzlWeiPuZfDBfcQCQIBER1M) · [Notebook](backup-dst.ipynb) · [Results CSV](results.csv)

## What happened on 30 March 2025?

Saturday’s 02:30 in Vienna was 01:30 UTC. Sunday had no local 02:30. Monday’s 02:30 was 00:30 UTC. The elapsed time from Saturday to Monday was 47 hours. At the autumn change, two instants have the same wall time. This model fires only at the first one.

| Location | Maximum gap at 01:30 | At 02:30 | At 03:30 |
| --- | ---: | ---: | ---: |
| Vienna | 25 h | 47 h | 25 h |
| London | 47 h | 25 h | 25 h |
| New York | 25 h | 47 h | 25 h |
| Lord Howe Island | 24.5 h | 24.5 h | 24.5 h |
| Kolkata | 24 h | 24 h | 24 h |

## How we tested 32,880 local timestamps

For each of 2,192 dates and 15 location-time combinations, we tried both values of Python’s [fold flag](https://docs.python.org/3/library/zoneinfo.html). We converted both candidates to UTC and back, discarded wall times that failed to round-trip, and deduplicated equal instants. We used the previous 31 December as the baseline. The CSV retains only anomalies. A blank elapsed time means the scheduler skipped that day, and the next interval measures from the last actual start.

The test uses historical [IANA time-zone data](https://www.iana.org/time-zones) installed on the host. A local Python environment without zone data needs the tzdata package. The policy is explicit because [scheduler behavior](https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html) varies. This is a calendar replay, not an observation of a provider outage.

## How to turn this into a restore drill

Change the sample location, hour and minute in the last calculation. Inspect both transitions and compare against UTC job history. Systems that move a missing trigger forward or execute both repeated instants will produce different results.

For a real recovery point objective, measure the age of the newest independently restorable data at failure time. Start times here assume instantaneous successful backups. Completion delay, failed jobs and replication lag can increase exposure. If the limit is 24 elapsed hours, budget headroom for those delays, monitor age continuously and test a restore on both sides of the clock change.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py backup-dst` from the repository root.

Wavect GmbH (2026). [*Can a daily backup leave a 47-hour gap in Vienna?*](https://github.com/wavect/research/blob/v1.1.0/studies/backup-dst/README.md) Version 1.0. Include the input assumptions with the result.

[DevOps and platform engineering](https://wavect.io/services/devops-platform-engineering/) · [All studies](../../README.md)
