#!/usr/bin/env python3
"""Extractive PDF/text summarizer: scores sentences by word frequency."""
import argparse
import re
from collections import Counter

STOP = set("""a an the and or but if then of to in on at for with by from is are was were be been it its this that
these those as not no we you they he she i his her their our your can will would should could may might do does did
has have had so than too very also into over about more most such""".split())


def extract_text(path):
    if path.lower().endswith(".pdf"):
        from pypdf import PdfReader  # lazy import: only needed for PDFs
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    with open(path, encoding="utf-8") as f:
        return f.read()


def summarize(text, n=5):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)) if len(s.strip()) > 20]
    words = [w for w in re.findall(r"[a-zA-Z']+", text.lower()) if w not in STOP and len(w) > 2]
    freq = Counter(words)
    if not freq:
        return []
    top = max(freq.values())
    scores = {}
    for i, s in enumerate(sentences):
        tokens = [w for w in re.findall(r"[a-zA-Z']+", s.lower()) if w in freq]
        scores[i] = sum(freq[w] / top for w in tokens) / (len(tokens) or 1) if tokens else 0
    best = sorted(sorted(scores, key=scores.get, reverse=True)[:n])  # keep original order
    return [sentences[i] for i in best]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Summarize a PDF or text file.")
    ap.add_argument("file")
    ap.add_argument("-n", type=int, default=5, help="number of sentences")
    args = ap.parse_args()
    for line in summarize(extract_text(args.file), args.n):
        print("-", line)
