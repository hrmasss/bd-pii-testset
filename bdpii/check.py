"""Format checks on the data file. Run by the tests and by CI.

uv run python -m bdpii.check
"""

import json
import re
import sys

from bdpii.generate import DATA
from bdpii.values import to_western_digits

LABELS = {"PERSON", "PHONE", "ADDRESS", "NATIONAL_ID", "TAX_ID", "PASSPORT", "BANK_ACCOUNT"}
FORMS = {"bangla": ("bn", "native"), "english": ("en", "native"), "banglish": ("bn", "romanised")}
# The shape of each number once Bangla digits are folded and spaces and hyphens are removed.
SHAPES = {
    ("PHONE", None): r"(\+?88)?01[3-9]\d{8}",
    ("NATIONAL_ID", "nid"): r"\d{10}|\d{13}|(19|20)\d{15}",
    ("NATIONAL_ID", "birth_registration"): r"(19|20)\d{15}",
    ("TAX_ID", "tin"): r"\d{12}",
    ("PASSPORT", None): r"[A-Z]{2}\d{7}|[A-Z]\d{8}",
    ("BANK_ACCOUNT", None): r"\d{13,17}",
}
BANGLA_SCRIPT = re.compile(r"[\u0980-\u09ff]")


def read(path=DATA):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def problems(records):
    """Every broken rule as one line of text. An empty list means the file is sound."""
    found = []
    if not 500 <= len(records) <= 1000:
        found.append(f"{len(records)} texts, expected 500 to 1,000")
    if len({r["id"] for r in records}) != len(records):
        found.append("ids are not unique")
    seen = set()  # (kind, digit script) pairs that occur
    for r in records:
        where, text = r["id"], r["text"]
        if FORMS.get(r["form"]) != (r["language"], r["style"]):
            found.append(f"{where}: form, language and style disagree")
        if r["pii_free"] != (not r["spans"]):
            found.append(f"{where}: pii_free does not match the spans")
        if r["origin"] != "machine_generated" or not isinstance(r["human_checked"], bool):
            found.append(f"{where}: origin or human_checked is wrong")
        if r["human_checked"] != ("human_check" in r):
            found.append(f"{where}: human_checked and human_check disagree")
        bangla_share = len(BANGLA_SCRIPT.findall(text)) / len(text)
        if (r["form"] == "bangla" and bangla_share < 0.4) or (r["form"] != "bangla" and bangla_share > 0):
            found.append(f"{where}: script does not fit form {r['form']}")
        end = 0
        for s in r["spans"]:
            if text[s["start"] : s["end"]] != s["text"]:
                found.append(f"{where}: span text does not match its offsets")
            if s["start"] < end or s["end"] <= s["start"]:
                found.append(f"{where}: spans overlap or are out of order")
            end = s["end"]
            if s["label"] not in LABELS:
                found.append(f"{where}: unknown label {s['label']}")
            kind = (s["label"], s.get("id_type"))
            if kind in SHAPES:
                folded = re.sub(r"[ -]", "", to_western_digits(s["text"]))
                if not re.fullmatch(SHAPES[kind], folded):
                    found.append(f"{where}: {s['text']} does not have the shape of {kind}")
                seen.add((kind, "bangla" if folded != re.sub(r"[ -]", "", s["text"]) else "western"))
    for kind in SHAPES:
        for script in ("bangla", "western"):
            if (kind, script) not in seen:
                found.append(f"{kind} never appears in {script} digits")
    for form in FORMS:
        if not any(r["form"] == form for r in records):
            found.append(f"no {form} texts")
    return found


if __name__ == "__main__":
    issues = problems(read())
    print("\n".join(issues) if issues else "data file is sound")
    sys.exit(1 if issues else 0)
