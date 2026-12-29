"""Generate the OCR evidence CSV on stdout. Requires Tesseract with eng,
Pillow 11.3.0 and the DejaVu fonts supplied with matplotlib 3.10.3.
All fixtures are generated in memory. No invoices or network access needed.
"""
import csv
import io
import os
import subprocess
import sys

from importlib.metadata import distribution
from itertools import product
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw

FONTS = Path(distribution("matplotlib").locate_file("matplotlib/mpl-data/fonts/ttf"))
# Two disjoint sets of 16 positive integer cent values.
PANELS = {
    "A": [101, 1099, 8008, 9999, 19005, 70077, 80080, 99999,
          100001, 123456, 178990, 250000, 501288, 888888, 1919191, 12345678],
    "B": [909, 2025, 3355, 9471, 12008, 43112, 66339, 98760,
          103405, 224499, 353867, 642181, 781100, 951028, 7654321, 91002887],
}


# Follow-up panel. Four further 16-row sheets at seven points only.
# Keep the sampled values frozen across Python implementations.
PANELS.update({
    "C": [5649292, 3322397, 8256955, 4103898, 8759146, 3992912, 8756989, 719664, 4298285, 2605676, 883789, 9327309, 1631433, 959988, 7103641, 7958529],
    "D": [1469912, 145126, 4509035, 109244, 7840993, 3675301, 3538284, 5667417, 7562850, 2462400, 9481420, 9728492, 1602147, 6020908, 4383347, 334983],
    "E": [6093172, 2286263, 5432216, 3770209, 4701810, 1146948, 2067903, 3378090, 4095744, 9244806, 9827454, 9013043, 156699, 9748360, 1563398, 4226695],
    "F": [2535886, 2051714, 7540472, 3853829, 6885099, 3812204, 9201826, 6957879, 9119754, 7741577, 5042994, 3994598, 1956228, 6251175, 449380, 715897],
})


def format_amount(n, locale):
    whole, cents = divmod(n, 100)
    s = f"{whole:,}.{cents:02d}"
    return s if locale == "US" else s.translate(str.maketrans(".,", ",."))


def read_sheet(panel, family, points, mode, locale):
    dpi = mode if isinstance(mode, int) else 96
    # Right-aligned, one numeric column, deliberately known row boundaries.
    height = round(20 * dpi / 72)
    width = 3 * dpi
    image = Image.new("L", (width, 18 * height), 255)
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(str(FONTS / ("DejaVu" + family + ".ttf")),
                              round(points * dpi / 72), layout_engine=ImageFont.Layout.BASIC)
    target = [format_amount(n, locale) for n in PANELS[panel]]
    for i, value in enumerate(target):
        assert draw.textlength(value, font=font) < width - dpi / 2
        draw.text((width - dpi // 4, round((i + 1.5) * height)), value,
                  anchor="rm", font=font, fill=0)
    native_height = image.height
    if mode in ("cubic", "nearest"):
        method = Image.Resampling.BICUBIC if mode=="cubic" else Image.Resampling.NEAREST
        image = image.resize((round(width*300/96), round(native_height*300/96)), method)
        height = image.height / 18
    if not isinstance(mode, int):
        dpi = 300
    buf = io.BytesIO()
    image.save(buf, format="PNG", dpi=(dpi, dpi))
    raw = subprocess.run(["tesseract", "stdin", "stdout", "-l", "eng", "--psm", "6",
                          "--dpi", str(dpi), "tsv"], input=buf.getvalue(), check=True,
                         capture_output=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
    groups = [[] for _ in target]
    for word in csv.DictReader(io.StringIO(raw.stdout.decode()), delimiter="\t", quoting=csv.QUOTE_NONE):
        if word["level"] != "5" or not word["text"].strip():
            continue
        row = int((int(word["top"]) + int(word["height"])/2) // height) - 1
        if not 0 <= row < len(groups):
            raise ValueError("Unexpected token outside the fixture")
        groups[row].append((int(word["left"]), word["text"], float(word["conf"])))
    for i, words in enumerate(groups):
        read = "".join(w[1] for w in sorted(words))
        conf = min((w[2] for w in words), default=-1)
        yield panel, family, points, mode, locale, i+1, PANELS[panel][i], target[i], read, conf


def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("panel font pt mode locale line cents target observed confidence".split())
    for spec in product(PANELS, ("Sans", "Serif"), (7, 9, 11), (96, 150, 200, 300, "tag", "cubic", "nearest"), ("DE", "US")):
        if spec[0] in ("A", "B") or spec[2] == 7:
            out.writerows(read_sheet(*spec))


if __name__ == "__main__":
    main()
