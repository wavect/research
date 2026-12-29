# Does upscaling a scan improve invoice amount OCR?

**Bicubic enlargement cut accepted errors from 18 to one on 384 clean synthetic fields. The remaining error changed 5,012.88 to 53,012.88. Its absolute error was 3.16 times the combined absolute error of the original 18 misreads.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0

[Run in Google Colab](https://colab.research.google.com/drive/1wZRwIbuJqkIijNy1a6gMXhZJtVrpDR-D) · [Notebook](ocr-amounts.ipynb) · [Results CSV](results.csv) · [Input CSV](input.csv) · [Collection code](collect.py)

## What changes when you still have the original?

A finance team might have a source document it can render again, or just a small raster. We tested both situations with Tesseract. Each row has a known position, amount and notation. A strict parser accepts only positive-format amounts with the expected thousands separators and exactly two decimals. A failed parse goes to review. A wrong amount that passes is counted separately.

| Pixel source and treatment | Initial review / 384 | Initial wrong accepted | Sum of absolute errors in amount units | Follow-up review / 256 | Follow-up wrong accepted |
| --- | ---: | ---: | ---: | ---: | ---: |
| Render at 96 dpi | 55 | 18 | 15,212.25 | 140 | 17 |
| Same pixels tagged and declared as 300 dpi | 55 | 18 | 15,212.25 | 140 | 17 |
| 96 enlarged to 300 with nearest neighbor | 20 | 22 | 843,006.00 | 34 | 19 |
| 96 enlarged to 300 with bicubic interpolation | 0 | 1 | 48,000.00 | 2 | 0 |
| Render from source at 150 dpi | 0 | 0 | 0 | 1 | 0 |
| Render from source at 200 dpi | 0 | 0 | 0 | 0 | 0 |
| Render from source at 300 dpi | 3 | 0 | 0 | 15 | 0 |

All rows above use strict parsing without an added confidence cutoff. A rejected field contributes no amount error to this metric. Always report review workload alongside error magnitude. Amount units are synthetic and the sum represents neither expected loss nor payments made.

## A decision rule tested on new numbers

After inspecting panels A and B, we selected three checks to carry forward to C through F. Each row shows **fields sent to review / wrong amounts accepted**. Agreement requires two valid parses returning identical integer cents.

| Rule | Initial 384 | Follow-up 256 |
| --- | ---: | ---: |
| Bicubic, minimum token confidence 80 | 4 / 0 | 5 / 0 |
| Original 96 and bicubic agree | 74 / 0 | 158 / 0 |
| Nearest neighbor and bicubic agree | 43 / 0 | 55 / 0 |

Bicubic alone already accepted zero wrong fields in the follow-up. The confidence filter added three reviews there with no observed gain. The follow-up cannot establish that the threshold prevents future errors. Both agreement rules reuse the same pixels and OCR engine, so their mistakes can be correlated.

## Find the costly error

Filter the input to panel A, Sans, 9 points, US, line 13, mode cubic. The OCR confidence was 74.930138. The extra digit preserved the comma placement and two decimals. That single wrong field carried 4,800,000 cents of absolute error. In panel B, Serif, 11 points, US, line 11, nearest neighbor changed 3,538.67 to 3,938.67 at confidence above 91. A confidence score has no direct interpretation as a probability of a correct payment.

The notebook also tests stripping everything except digits and treating the result as cents. On the follow-up at 96 dpi it accepted all 256 fields, including 68 errors. Strict parsing reduced that to 17 errors among 116 accepted and sent 140 to review. Recalculate with your own notation and independent reference amounts before choosing a policy. Check signs, credits, zero-decimal currencies and ambiguous locale separately.

## Reproduce the 4,480 OCR reads

* Initial panels A and B contain 32 chosen values, two DejaVu fonts, three sizes (7, 9 and 11 points) and two notations (1,234.56 and 1.234,56). The follow-up uses 64 additional amounts in four panels at seven points only. We froze the values from Python's `random.Random(27451).sample(range(100000,10000000),64)` in cents. The follow-up changes amount distribution and size mix together.
* Seven treatments of 640 fields give 280 clean single-column images with 16 right-aligned rows each. The native treatments rasterize text at the requested size. The tag treatment changes PNG metadata and the declared OCR resolution. Bicubic and nearest neighbor enlarge the same low-resolution raster by 300/96 in each dimension, with rounding.
* The notebook scores saved reads. To regenerate them locally, run `python collect.py > rerun.csv` with Pillow 11.3.0, matplotlib 3.10.3 for fonts, Tesseract 5.5.1, Leptonica 1.86.0 and the English language file. Our eng.traineddata SHA-256 was `7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2`. Font rasterization and engine builds may change results. The engine uses page segmentation mode 6. We assign word boxes to rows by vertical midpoint, concatenate tokens left to right and use the minimum word confidence.
* The output covers both parsers, every single treatment and pair, five cutoffs and notation subgroups. Initial combines A and B, so avoid summing overlapping rows.

**Limits.** These are correlated readings of typeset columns. There is no skew, blur, compression, field discovery, vendor layout variation or handwriting. Even a perfect result here cannot validate automated posting. The [Tesseract quality guide](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) discusses resolution and other image conditions. A practical next test is a document-level holdout from unfamiliar suppliers, with deliberate examples of large amounts and a separate review budget.

## Cite this study

Wavect GmbH (2026). [Does upscaling a scan improve invoice amount OCR?](https://github.com/wavect/research/blob/v1.2.0/studies/ocr-amounts/README.md) Version 1.0 in Wavect Research 1.2.0. Include the sample and measurement limits when quoting results.

[All studies](../../README.md) · [Independent CSV checks](../../crosscheck.py) · [Wavect’s document AI work](https://wavect.io/services/document-ai/)
