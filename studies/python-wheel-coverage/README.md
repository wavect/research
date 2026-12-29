# Which Python upgrades lose prebuilt wheels on Windows ARM64 and Linux?

**In a panel of 12 Python packages, the March 2026 releases had matching CPython 3.14 wheels for all 12 on Windows x64, 10 on Windows ARM64 and 11 on musl Linux x64. The missing Windows ARM64 tags belonged to grpcio and pyarrow. The missing musl tag belonged to scikit-learn.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · PyPI files

[Run in Google Colab](https://colab.research.google.com/drive/1dI5h28Tnce7et0J0Dgpl4MVZdV6w9lmH) · [Notebook](python-wheel-coverage.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv) · [Rebuild the input](collect.py)

## Why a green x64 build can hide an upgrade blocker

An x64 build says little about an ARM laptop or a small container image. For each of two cutoffs we selected one release per package, then checked the same versions on six platform families and three standard CPython interpreters. A cell counts packages with at least one matching filename. Several wheels for a package count once.

| Cutoff and interpreter | manylinux x64 | manylinux ARM64 | musllinux x64 | macOS ARM64 | Windows x64 | Windows ARM64 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| June 2025, 3.13 | 12 | 12 | 11 | 12 | 12 | 5 |
| June 2025, 3.14 | 2 | 2 | 1 | 2 | 2 | 1 |
| March 2026, 3.14 | 12 | 12 | 11 | 12 | 12 | 10 |

The June 2025 row for 3.14 is a forward-looking tag check from before the final interpreter release. The later panel uses newer package releases. This comparison cannot isolate the effect of changing Python alone.

## Reconstruct the panel

We collected public [PyPI JSON metadata](https://docs.pypi.org/api/json/) on 29 December 2026. For each package we took the highest stable, non-development release under Python version ordering with a currently non-yanked file uploaded by the end of 30 June 2025 or 31 March 2026 UTC. We included only currently non-yanked wheels uploaded by that cutoff. Deleted files and earlier yank states cannot be reconstructed. This is a retrospective sample.

The frozen input has 648 rows. Each retains the cutoff, package, selected release, CPython tag and platform field. For example, inspect the [PyArrow 23.0.1 files](https://pypi.org/project/pyarrow/23.0.1/#files). We matched equal interpreter and ABI tags cp312, cp313 and cp314, split dotted alternatives, and counted macOS universal2 for ARM64. See the [wheel tag specification](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/).

## How to use this before a migration

Change the three-package subset in the last calculation. Compare the gaps for a deployment target and a developer laptop. Then use your actual pinned requirements in a clean target build with binary-only installation and run the test suite. An unpublished wheel and an incompatible dependency solver result require different remedies.

This narrow audit excludes stable ABI, universal Python and free-threaded wheels. It ignores libc and OS minimums, transitive dependencies and runtime imports. A missing exact tag merits investigation. A matching tag cannot establish that the stack installs or works. The panel was chosen for common data and API workloads and does not represent all of PyPI.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py python-wheel-coverage` from the repository root.

Wavect GmbH (2026). [*Which Python upgrades lose prebuilt wheels on Windows ARM64 and Linux?*](https://github.com/wavect/research/blob/v1.1.0/studies/python-wheel-coverage/README.md) Version 1.0. Include the input assumptions with the result.

[Software maintenance](https://wavect.io/services/software-maintenance/) · [All studies](../../README.md)
