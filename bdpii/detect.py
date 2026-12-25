"""Run one detector over the set and save what it found.

    uv run python -m bdpii.detect regex
    uv run --group detectors python -m bdpii.detect presidio | gliner | privacy_filter | banglakit

Writes results/predictions/<name>.jsonl, one line per text: {"id", "spans": [{"start", "end", "label"}]},
and results/predictions/<name>.meta.json with the tool versions and the time taken.
Each tool's own labels are mapped to the seven labels of this set. A label with no match keeps
the tool's name, so the scorer counts it only when labels are ignored.
"""

import argparse
import json
import random
import re
import time
from importlib.metadata import version

from bdpii.check import read
from bdpii.generate import ROOT
from bdpii.values import to_western_digits

PREDICTIONS = ROOT / "results" / "predictions"

# ---------------------------------------------------------------- plain regex baseline
# Shape only, no context words, no names or addresses. Bangla digits are folded first.
# A bare 10 or 13 digit number is called a national ID, 12 digits a TIN, 14 to 16 a bank account.
SHAPES = [
    ("PHONE", r"(?:\+?880 ?|0)1[3-9]\d{2}[- ]?\d{6}"),
    ("PASSPORT", r"[A-Z]{2}\d{7}|[A-Z]\d{8}"),
    ("BANK_ACCOUNT", r"\d{4}-\d{4}-\d{5,9}|\d{14,16}"),
    ("NATIONAL_ID", r"\d{17}|\d{13}|\d{3} \d{3} \d{4}|\d{10}"),
    ("TAX_ID", r"\d{12}"),
]
BASELINE = re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(f"(?P<{label}>{shape})" for label, shape in SHAPES) + r")(?![A-Za-z0-9])")


def regex():
    def run(text):
        return [(m.start(), m.end(), m.lastgroup, 1.0) for m in BASELINE.finditer(to_western_digits(text))]

    return run, {"regex": "this repo"}


# ---------------------------------------------------------------- existing detectors


def presidio():
    from presidio_analyzer import AnalyzerEngine

    labels = {
        "PERSON": "PERSON",
        "PHONE_NUMBER": "PHONE",
        "LOCATION": "ADDRESS",
        "US_BANK_NUMBER": "BANK_ACCOUNT",
        "IBAN_CODE": "BANK_ACCOUNT",
        "US_PASSPORT": "PASSPORT",
        "US_ITIN": "TAX_ID",
        "DATE_TIME": "DATE",
        "EMAIL_ADDRESS": "EMAIL",
        "CREDIT_CARD": "PAYMENT_CARD",
        "URL": "URL",
        "IP_ADDRESS": "IP_ADDRESS",
        "US_DRIVER_LICENSE": "DRIVERS_LICENSE",
    }
    engine = AnalyzerEngine()  # defaults: spaCy en_core_web_lg and the English recognisers

    def run(text):
        return [(r.start, r.end, labels.get(r.entity_type, r.entity_type), r.score) for r in engine.analyze(text=text, language="en")]

    return run, {"presidio-analyzer": version("presidio-analyzer"), "spacy": version("spacy"), "en_core_web_lg": version("en_core_web_lg")}


def gliner():
    from gliner import GLiNER

    name, threshold = "urchade/gliner_multi_pii-v1", 0.5
    prompts = {
        "person": "PERSON",
        "phone number": "PHONE",
        "address": "ADDRESS",
        "national id number": "NATIONAL_ID",
        "birth registration number": "NATIONAL_ID",
        "tax identification number": "TAX_ID",
        "passport number": "PASSPORT",
        "bank account number": "BANK_ACCOUNT",
    }
    model = GLiNER.from_pretrained(name)

    def run(text):
        found = model.predict_entities(text, list(prompts), threshold=threshold)
        return [(e["start"], e["end"], prompts[e["label"]], e["score"]) for e in found]

    return run, {"model": name, "threshold": threshold, "prompts": list(prompts), "gliner": version("gliner")}


def privacy_filter():
    from transformers import pipeline

    name = "openai/privacy-filter"
    labels = {
        "private_person": "PERSON",
        "private_phone": "PHONE",
        "private_address": "ADDRESS",
        "account_number": "BANK_ACCOUNT",
        "private_email": "EMAIL",
        "private_url": "URL",
        "private_date": "DATE",
        "secret": "SECRET",
    }
    pipe = pipeline("token-classification", model=name, aggregation_strategy="simple", dtype="auto")

    def run(text):
        return [(e["start"], e["end"], labels.get(e["entity_group"], e["entity_group"]), float(e["score"])) for e in pipe(text)]

    return run, {
        "model": name,
        "transformers": version("transformers"),
        "torch": version("torch"),
        "decoding": "transformers pipeline, aggregation_strategy simple",
    }


def banglakit():
    from banglakit.pii import scan

    labels = {
        "bd_nid": "NATIONAL_ID",
        "bd_birth_reg": "NATIONAL_ID",
        "bd_phone": "PHONE",
        "bd_landline": "PHONE",
        "bd_passport": "PASSPORT",
        "email": "EMAIL",
    }

    def run(text):
        return [(d.start, d.end, labels.get(str(d.kind), str(d.kind)), 1.0) for d in scan(text)]  # bn-BD, every confidence

    return run, {"banglakit": version("banglakit"), "settings": "scan(text), locale bn-BD, min_confidence low (defaults)"}


DETECTORS = {"regex": regex, "presidio": presidio, "gliner": gliner, "privacy_filter": privacy_filter, "banglakit": banglakit}


# ---------------------------------------------------------------- the same clean-up for every tool


def tidy(text, found):
    """Trim spaces from span edges, keep the best of any overlapping spans, join same-label spans split by spaces."""
    spans = []
    for start, end, label, score in found:
        while start < end and text[start].isspace():
            start += 1
        while end > start and text[end - 1].isspace():
            end -= 1
        if start < end:
            spans.append((start, end, label, score))
    kept = []
    for span in sorted(spans, key=lambda s: (-s[3], s[0] - s[1])):  # best score first, then longest
        if all(span[1] <= k[0] or k[1] <= span[0] for k in kept):
            kept.append(span)
    joined = []
    for start, end, label, _ in sorted(kept):
        if joined and joined[-1]["label"] == label and not text[joined[-1]["end"] : start].strip(" "):
            joined[-1]["end"] = end
        else:
            joined.append({"start": start, "end": end, "label": label})
    return joined


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("detector", choices=DETECTORS)
    parser.add_argument("--sample", type=int, help="run on a fixed random sample of this many texts")
    args = parser.parse_args()
    records = read()
    if args.sample:
        chosen = set(random.Random(0).sample(range(len(records)), args.sample))
        records = [r for i, r in enumerate(records) if i in chosen]
    run, meta = DETECTORS[args.detector]()
    PREDICTIONS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    with open(PREDICTIONS / f"{args.detector}.jsonl", "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps({"id": r["id"], "spans": tidy(r["text"], run(r["text"]))}) + "\n")
    meta.update(texts=len(records), seconds=round(time.time() - started, 1))
    (PREDICTIONS / f"{args.detector}.meta.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
    print(f"{args.detector}: {len(records)} texts in {meta['seconds']} s")


if __name__ == "__main__":
    main()
