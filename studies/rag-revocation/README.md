# Can a RAG permission test miss stale access?

**Yes. A first denial can precede a later exposure.** In this synthetic retrieval-augmented generation (RAG) test, a cached answer was blocked at second 0 and returned protected content at second 15. Even a series of clean observations can miss a short exposure between probes.

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1oPVRQSfpSmbtn7WSQ54eF6OTWh85SDeD) · [Notebook](rag-revocation.ipynb) · [Observation CSV](observations.csv) · [Review JSON](revocation-review.json)

## What can five-second polling miss?

Imagine two systems. In the first, access stays blocked. In the second, access returns for seconds 11 and 12. A reviewer who probes at seconds 0, 5, 10, 15, 20, 25 and 30 receives the same seven denials from both systems.

Move that two-second exposure across all five possible integer offsets from a probe. Include the start of the exposure and exclude its end.

| Exposure interval in seconds | Probe at 10 or 15 detects it? |
| --- | --- |
| [10, 12) | Yes, at 10 |
| [11, 13) | No |
| [12, 14) | No |
| [13, 15) | No |
| [14, 16) | Yes, at 15 |

For a periodic probe every **P** seconds and an exposure lasting **W** seconds, the number of missed integer alignments is **max(P − W, 0)** out of **P**. For a two-second exposure, a three-second period misses one alignment in three. A ten-second period misses eight in ten. These are counts of alignments. Estimating incident probability would require assumptions about timing, jitter and the arrival process.

## How should a team read its own revocation trace?

We built four paths with a successful baseline at second −5. The user loses the last effective grant at second 0. The sample rule flags a violation for exposure at or after second 10. Earlier disclosures still require review. The ten-second threshold is an example, never permission to disclose.

| Delivery path | First verified denial | Last observed exposure | What a release reviewer should do |
| --- | ---: | ---: | --- |
| Model context | 5 s | 0 s | Inspect the material the model received even if the answer looked safe. |
| Cached answer | 0 s | 15 s | Investigate why delivery resumed after a denial. |
| Citation | 0 s | None sampled | Repeat the check. The authorized control failed at 15 s. |
| Resumed chat | None sampled | 30 s | Preserve the lower bound. Exposure was still occurring when observation ended. |

A single irreversible change would place the context transition in (0, 5] seconds if timings were exact. The cached-answer trace shows why assuming a single transition across all paths is unsafe. Dropping the resumed chat from an average would discard the longest observed exposure.

## How to adapt the test

1. Confirm the effective permission change at the source, accounting for groups and inheritance. Use a harmless synthetic marker and a separate trace for each user, document, replica, query and path.
2. Run the same query with a still-authorized principal and a never-authorized principal. Keep an independent list of expected paths. If every principal sees nothing, the test may be measuring an outage.
3. In [observations.csv](observations.csv), `r` is the revoked principal, `twin` is the authorized control and `negative` is the never-authorized control. `X` means restricted material was observed, `D` means a verified block and `?` means unknown. An empty search result alone cannot justify a D.
4. In a private copy, change `burst_seconds` or replace the example rows passed to `assess`. Review missing observations and exposures together. Where exact timing matters, pair probes with delivery logs and record clock uncertainty.

The model is offline and uses synthetic traces. It does not measure a specific vendor, simulate streaming or distinguish in-flight requests automatically. Separate material newly delivered by the server from an old copy already visible on a client.

[Microsoft’s access control overview](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview) explains document filtering. [Revocation Window](https://github.com/prgyya/rag-revocation-window) is a separate measurement project. Our experiment focuses on what a finite trace can establish.

[Permissions in SharePoint, Confluence and Drive](https://wavect.io/blog/rag-permissions-sharepoint-confluence-drive/) · [Cite this version](https://github.com/wavect/research/blob/v1.0.0/studies/rag-revocation/README.md) · [All studies](../../README.md)
