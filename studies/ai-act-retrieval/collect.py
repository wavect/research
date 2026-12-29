"""Recompute rank evidence using the original 2024 Official Journal text.
Run python collect.py > rerun.csv or pass two local paths (English then German).
Python 3.10+ standard library. No model or remote inference calls.
"""
from collections import Counter
import csv
import math
from pathlib import Path
import re
import sys
import unicodedata
from urllib.request import urlopen
import xml.etree.ElementTree as ET

BASE = "https://publications.europa.eu/resource/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1"
SUFFIX = {"en": ".0006.03/DOC_1", "de": ".0004.03/DOC_1"}


def corpus(xml):
    parsed = ET.fromstring(xml)
    docs = {}
    for element in parsed.iter():
        key = element.get("id", "")
        if re.fullmatch("art_[0-9]+", key):
            i = int(key[4:])
            if i in docs:
                raise ValueError("Duplicate article")
            docs[i] = " ".join("".join(element.itertext()).split())
    if sorted(docs) != list(range(1, 114)):
        raise ValueError("Expected 113 articles")
    return docs


def tokens(text, mode):
    words = re.findall(r"[^\W\d_]+", unicodedata.normalize("NFC", text).casefold())
    if mode == "words":
        return words
    return [word[i:i+4] for word in words for i in range(len(word)-3)]


def index(docs, mode, max_df=1):
    counts = {i: Counter(tokens(text, mode)) for i, text in docs.items()}
    lengths = {i: sum(c.values()) for i, c in counts.items()}
    average = sum(lengths.values()) / len(lengths)
    df = Counter(term for counts_i in counts.values() for term in counts_i)
    def score(query):
        terms = sorted(set(tokens(query, mode)))
        result = {}
        for i, hits in counts.items():
            norm = 1.2 * (0.25 + 0.75 * lengths[i] / average)
            result[i] = round(math.fsum(
                math.log(1 + (len(docs)-df[t]+0.5)/(df[t]+0.5))
                * hits[t]*2.2/(hits[t]+norm) for t in terms if hits[t] and df[t] <= len(docs)*max_df), 12)
        return result
    return score


def main():
    if len(sys.argv) not in (1, 3):
        raise SystemExit("Pass two local files or no arguments")
    with Path(__file__).with_name("questions.csv").open(encoding="utf-8") as f:
        questions = list(csv.DictReader(f))
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("article lang style question method target_rank top_five positive_scores".split())
    for i, lang in enumerate(("en", "de")):
        if len(sys.argv)==3:
            raw = Path(sys.argv[i+1]).read_bytes()
        else:
            with urlopen(BASE + SUFFIX[lang], timeout=45) as response:
                raw = response.read()
        docs = corpus(raw)
        scorers = {mode:index(docs, mode) for mode in ("words", "grams")}
        scorers["pruned"] = index(docs, "words", 0.25)
        for item in questions:
            target = int(item["article"])
            for style in ("plain", "formal"):
                question = item[f"{lang}_{style}"]
                ranks = {}
                for mode, score in scorers.items():
                    scores = score(question)
                    order = sorted((k for k in scores if scores[k]>0), key=lambda k:(-scores[k], k))
                    ranks[mode] = {k:j+1 for j,k in enumerate(order)}
                fusion = {k:sum(1/(60+rank[k]) for rank in (ranks["words"],ranks["grams"]) if k in rank)
                          for k in docs}
                order = sorted((k for k in fusion if fusion[k]>0), key=lambda k:(-fusion[k],k))
                ranks["fusion"] = {k:j+1 for j,k in enumerate(order)}
                for mode, rank in ranks.items():
                    out.writerow([target, lang, style, question, mode, rank.get(target, ""),
                                  " ".join(map(str,list(rank)[:5])), len(rank)])


if __name__=="__main__":
    main()
