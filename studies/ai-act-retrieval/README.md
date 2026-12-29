# Can EU AI Act search find the right article when people use everyday language?

**Word-based BM25 retrieved the designated article in the first three results for 56 of 60 formal questions and 16 of 60 everyday questions. In this English and German test, switching to character fragments recovered 13 everyday targets and lost six.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1LGjdIRLCd_CW0SObEVLYOoxuKYaWrAli) · [Notebook](ai-act-retrieval.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv) · [Collection code](collect.py) · [Question pairs](questions.csv)

## The question behind the test

An employee types “Where can I complain if I think a company broke these rules?” A compliance team might test the same topic with “Who may lodge a complaint with a market surveillance authority?” A retrieval system that ranks Article 85 first for the formal question puts it **92nd** for the employee question. A generator receiving the first three articles never sees that target.

We wrote 30 question sets, each with a formal and everyday question in English and German. Each set has one intended article chosen before ranking. That gives 60 pairs and 120 queries. Search runs separately in each language across all 113 numbered articles of the original [English](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) and [German](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/deu) Official Journal editions of Regulation (EU) 2024/1689. Each article includes its heading and body. Recitals and annexes are outside the index.

## What reached the first three results?

| Retrieval method | Formal hits / 60 | Everyday hits / 60 | Everyday EN / 30 | Everyday DE / 30 | Topics hit in both languages with everyday wording / 30 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Whole words | 56 | 16 | 7 | 9 | 4 |
| Within-word character 4-grams | 56 | 23 | 13 | 10 | 7 |
| Reciprocal rank fusion | 58 | 18 | 8 | 10 | 5 |
| Words with frequent terms excluded | 53 | 8 | 3 | 5 | 1 |

A hit means the designated article appeared at least once within the cutoff. With whole words, 15 pairs hit in both versions, 41 only in formal wording, one only in everyday wording and three in neither. Measuring only the net loss of 40 obscures the one improvement.

## Can we spend six review slots better?

We tried an exploratory alternative after inspecting the rankings. Give three slots to each of two methods, merge their candidates and leave duplicates unfilled. On everyday queries the union covered **29/60**, compared with **26/60** for six character results, **25/60** for six fused results and **23/60** for six word results. On formal questions, six character results reached 60/60 and the split reached 58/60. These are article budgets. Longer articles also cost more tokens and reading time.

## Two regression tests worth keeping

* **Complaint, Article 85.** The English everyday query moves from rank 92 to 1 with character fragments. “Complain” and “complaint” share fragments. Fusion places the article at 24. The German everyday query moves from 55 to 11, still outside a six-article budget.
* **Keeping documentation, Article 18.** For the everyday question about keeping paperwork for inspectors, the word method ranks the target second in both languages. Character fragments drop it to 12 in English and 26 in German. A team looking only at average improvement could ship both regressions.

Dropping any one topic with both languages still leaves character fragments ahead by five to nine everyday hits out of 58 at depth three. This checks sensitivity to a single topic. Pairs share targets across languages and the topics were deliberately selected, so this is not a population confidence interval.

## Reproduce and extend

The notebook scores frozen target ranks. The study folder includes the 30 sets in **questions.csv** and a collector. Run `python collect.py > rerun.csv` with that file alongside it to fetch the two fixed Publications Office documents and rebuild the rankings. Two local XHTML paths, English first, also work. To add topics, edit the question file, rerun the collector and update the input and size checks.

The collector normalizes to NFC, case-folds, extracts letter sequences and ignores digits. It scores unique query terms with BM25, k1 = 1.2 and b = 0.75. The character variant takes overlapping four-character sequences within each word. Fusion sums 1/(60 + rank) over word and character lists. The exploratory pruning variant drops query words appearing in more than a quarter of the articles while retaining the original document lengths. Positive scores only, with article number breaking ties. Blank rank means no positive score for the target. Mean reciprocal rank counts those misses as zero. The unordered union has no reciprocal rank.

For a deployment test, collect consented questions independently of the article headings, have reviewers label all acceptable citations and reserve unseen topics before choosing a retrieval method. Record where a retrieval miss becomes an unsupported answer. The [AI Act Evaluation Benchmark](https://arxiv.org/abs/2603.09435) provides related evaluation work. The questions here were written separately.

**Limits.** This is an authored stress test. Formal questions often echo headings. Everyday variants sometimes change specificity, omit the regulated role or ask a different subquestion about the same topic. “Approval logo” is an example of imprecise user vocabulary. The pairs cannot isolate a causal effect of phrasing. Other articles may also help. These results measure citation retrieval on a fixed historical text and say nothing about current legal obligations, answer accuracy or the performance of embedding models.

## Cite this study

Wavect GmbH (2026). [Can EU AI Act search find the right article when people use everyday language?](https://github.com/wavect/research/blob/v1.2.0/studies/ai-act-retrieval/README.md) Version 1.0 in Wavect Research 1.2.0. Include the sample and measurement limits when quoting results.

[All studies](../../README.md) · [Independent CSV checks](../../crosscheck.py) · [Wavect’s AI evaluation and LLMOps work](https://wavect.io/services/ai-evaluation-llmops/)
