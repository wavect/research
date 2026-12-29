# When can an AI agent retry duplicate a completed action?

**In 270 constructed timeout scenarios, always retrying with the same key produced 85 duplicate effects. Looking up the action before retrying reduced that count to 27. Waiting for a conclusive lookup avoided duplicates but left 120 decisions pending, including 60 with no completed action.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · 1,080 decisions

[Run in Google Colab](https://colab.research.google.com/drive/10OHvWRCl7AjIa-BYDI5YOWZAjGEAbYVT) · [Notebook](agent-retry.ipynb) · [Results CSV](results.csv)

## The dangerous interval between two clocks

Suppose an agent submits one approved order and receives no response. A committed request and a lost request look identical. In this example the provider stops remembering keys after 24 hours, while the independent order lookup is guaranteed conclusive only after 48 hours.

| Retry time | First order committed | First order never arrived |
| --- | --- | --- |
| Hour 23, same key | Existing result reused | One new order |
| Hour 24, same key and stale lookup | Two orders | One order |
| Hour 48, authoritative lookup before retry | Existing order found | One new order |

With a stable key and a lookup before retry, the duplicate region is **key lifetime ≤ retry time < conclusive lookup time**, conditional on an initial commit. The interval vanishes when the lookup becomes reliable before expiry. The test treats expiry as exact and assumes a committed effect stays hidden until the visibility boundary.

## What was enumerated?

We crossed three key lifetimes, nine retry times, five visibility delays and two initial outcomes. Each of four policies sees the same 270 cases. A fresh key duplicates all 135 prior commits. A hold policy waits whenever the lookup is inconclusive, even when provider deduplication could still help. Its pending count measures the availability cost at that decision instant.

The [Stripe API reference](https://docs.stripe.com/api/idempotent_requests) illustrates provider-specific key retention and parameter matching. The timings and outcomes in this experiment belong to a fictional provider. The model assumes identical payloads, one writer, one retry, a reliable second transport and no in-flight first request.

## How to turn the result into an acceptance test

Use the retry policy cell to change the provider lifetime and lookup delay. Filter results to duplicate effects, then compare the same timing with the initial commit flag reversed. If the provider offers no authoritative negative lookup, a missing record cannot establish that the action never happened.

Persist the approved intent, payload identity, key and provider reference outside the agent conversation. Test interruption after the external commit and before the local receipt. Route unresolved cases to reconciliation and assign an owner and deadline. Concurrent retries, changed payloads and a first request still in flight need separate tests.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py agent-retry` from the repository root.

Wavect GmbH (2026). [*When can an AI agent retry duplicate a completed action?*](https://github.com/wavect/research/blob/v1.1.0/studies/agent-retry/README.md) Version 1.0. Include the input assumptions with the result.

[Odoo and n8n recovery](https://wavect.io/blog/odoo-n8n-idempotency-recovery/) · [All studies](../../README.md)
