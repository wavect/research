# What does a name-only npm inventory miss between two releases?

**A name-only comparison of the npm CLI v11.0.0 and v11.1.0 repository lockfiles found 10 names added and one removed. It missed 83 retained names whose version sets changed. Those names accounted for 167 of 178 package-version additions and removals.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · Two lockfiles

[Run in Google Colab](https://colab.research.google.com/drive/1B0v5L2SeywnCJBroEoXPUwcyqYZ1k8CY) · [Notebook](npm-inventory-diff.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv) · [Rebuild the input](collect.py)

## Three valid counts answer different questions

| npm CLI lockfile | Installed-path entries in scope | Distinct name and version pairs | Distinct names | Names with multiple versions |
| --- | ---: | ---: | ---: | ---: |
| v11.0.0 | 1,331 | 1,085 | 829 | 213 |
| v11.1.0 | 1,341 | 1,095 | 838 | 214 |

The net change of ten pairs conceals 94 additions and 84 removals. For example, @babel/generator retained version 7.23.6 in both files while another instance moved from 7.26.3 to 7.26.5. Recording a single row per name can erase both the change and the surviving older version.

## Reproduce the extraction

Use the repository lockfiles at [v11.0.0](https://github.com/npm/cli/blob/a481f5728046929817e2282cd9e12ee66ce41307/package-lock.json) and [v11.1.0](https://github.com/npm/cli/blob/cab74ff7c25149d172cf5d612eb0a651eda531e3/package-lock.json). From the [packages map](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/), select paths containing node_modules/ and skip links. Use the entry’s declared name when present, otherwise the suffix after the last node_modules/ segment. Preserve scoped names and count occurrences of each exact name-version pair. The frozen input retains those counts. The two lockfiles each contain three alias entries whose declared names differ from the installed names.

This scope includes development tools, workspaces’ installed dependencies and optional entries. It describes repository declarations. No package was installed, audited for vulnerabilities or inspected for exploitability. A production artifact can have a different inventory.

## Which comparison should an acceptance test require?

Filter the output to “versions changed” and inspect both version sets. Switch the example label to “removed” to see which name disappeared. Confirm that the reported pair gains and losses reconcile to the raw set differences before reviewing the changes.

For a deployment decision, preserve the installed path, source and artifact identity in a separate manifest, then reconcile that against the shipped build. Our aggregation deliberately discards parent edges and locations. A move between parents, an unchanged version with different bytes, or two sources with the same name and version can be invisible here.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py npm-inventory-diff` from the repository root.

Wavect GmbH (2026). [*What does a name-only npm inventory miss between two releases?*](https://github.com/wavect/research/blob/v1.1.0/studies/npm-inventory-diff/README.md) Version 1.0. Include the input assumptions with the result.

[Software inventory and AI components](https://wavect.io/blog/ai-bill-of-materials-cyclonedx-spdx-2026/) · [All studies](../../README.md)
