"""Score every saved prediction file and write the results table.

    uv run python -m bdpii.report

Reads results/predictions/*.jsonl, scores each with the IndicPIIDetX scorer (third_party/indicpiidetx/score.py)
and writes results/RESULTS.md, results/scores/<name>.json and the table in the README. A detector that ran on a sample is scored
on that sample only.
"""

import json
import re
import sys

from bdpii.check import LABELS, read
from bdpii.detect import PREDICTIONS
from bdpii.generate import ROOT

sys.path.insert(0, str(ROOT / "third_party" / "indicpiidetx"))
import score as indic  # noqa: E402

VIEW = ",".join(label for label in indic.LABELS if label in LABELS)
ROWS = [
    ("regex", "Regex baseline (this repo)"),
    ("banglakit", "banglakit"),
    ("presidio", "Presidio"),
    ("gliner", "GLiNER multi PII"),
    ("privacy_filter", "openai/privacy-filter"),
]
HEADER = """| Detector | Texts | P | R | F1 | F1 Bangla | F1 English | F1 Banglish | Found, any label | Look-alike texts flagged |
|---|---|---|---|---|---|---|---|---|---|
"""


def score_file(name, gold):
    predictions = indic.read_jsonl(PREDICTIONS / f"{name}.jsonl")
    ids = {p["id"] for p in predictions}
    docs = [d for d in gold if d["id"] in ids]
    result = indic.score(docs, predictions, VIEW)
    result["by_form"] = {
        form: indic.score([d for d in docs if d["form"] == form], predictions, VIEW, bootstrap=0)["overlap_typed"]
        for form in ("bangla", "english", "banglish")
    }
    return result


def row(title, r):
    typed, free = r["overlap_typed"], r["pii_free"]
    cells = [
        title,
        r["documents"],
        *(f"{typed[k]:.3f}" for k in ("p", "r", "f1")),
        *(f"{r['by_form'][form]['f1']:.3f}" for form in ("bangla", "english", "banglish")),
        f"{r['overlap_untyped']['r']:.3f}",
        f"{free['flagged']} of {free['documents']}",
    ]
    return "| " + " | ".join(str(c) for c in cells) + " |\n"


def main():
    gold = read()
    out = ROOT / "results" / "scores"
    out.mkdir(parents=True, exist_ok=True)
    table = HEADER
    for name, title in ROWS:
        if (PREDICTIONS / f"{name}.jsonl").exists():
            result = score_file(name, gold)
            (out / f"{name}.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            table += row(title, result)
    (ROOT / "results" / "RESULTS.md").write_text(table, encoding="utf-8")
    readme = ROOT / "README.md"  # the README shows the same table, between two markers
    pattern = r"(<!-- results -->\n).*?(<!-- /results -->)"
    readme.write_text(
        re.sub(pattern, lambda m: m.group(1) + table + m.group(2), readme.read_text(encoding="utf-8"), flags=re.S), encoding="utf-8"
    )
    print(table)


if __name__ == "__main__":
    main()
