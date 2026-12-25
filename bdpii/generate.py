"""Build the test set from the templates. Same seed, same file.

    uv run python -m bdpii.generate

Writes data/bd_pii.jsonl. If review/marks.json exists (the export of the review page), its
marks are applied to the texts they were made on, and the count in DATASET_CARD.md is updated.
"""

import json
import random
import re
from pathlib import Path

from bdpii import values
from bdpii.templates import TEMPLATES

SEED = 20261225
PER_TEMPLATE = 7
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "bd_pii.jsonl"
MARKS = ROOT / "review" / "marks.json"
CARD = ROOT / "DATASET_CARD.md"

# Placeholder -> (label, id_type). The seven labels are a subset of the IndicPIIDetX labels.
LABELLED = {
    "phone": ("PHONE", None),
    "nid": ("NATIONAL_ID", "nid"),
    "brn": ("NATIONAL_ID", "birth_registration"),
    "tin": ("TAX_ID", "tin"),
    "passport": ("PASSPORT", None),
    "account": ("BANK_ACCOUNT", None),
    "address": ("ADDRESS", None),
}
LOOKALIKES = {
    "order": values.order,
    "invoice": values.invoice,
    "trx": values.transaction,
    "tracking": values.tracking,
    "ticket": values.ticket,
    "bond": values.bond,
    "model": values.model,
    "hotline": values.hotline,
}
KEEP_WESTERN = {"trx", "model", "invoice"}  # codes with letters all through them stay in Western digits
ADDRESS_WORD = {
    "bhai": {"bangla": ("ভাই", "আপা"), "english": ("bhai", "apa"), "banglish": ("vai", "apu")},
    "sir": {"bangla": ("স্যার", "ম্যাডাম"), "english": ("sir", "madam"), "banglish": ("sir", "madam")},
}
BANGLA_VOWEL_ENDINGS = "ািীুূেৈোৌঅআইঈউঊএঐওঔ"
PLACEHOLDER = re.compile(r"\{([a-z]+)(\d?)\}")


def fill(template, form, digits, document_type, rng):
    """Fill one template. Returns (text, spans). Offsets count Unicode code points, end exclusive."""
    people, made, spans, text, pos = {}, {}, [], "", 0
    birth_year = rng.randint(1960, 2005)
    lower = form == "banglish" and rng.random() < 0.35  # people often type names without capitals
    upper = form == "english" and document_type == "form" and rng.random() < 0.3  # as printed on an ID card

    def who(key, gender=None):
        if key not in people:
            people[key] = values.person(rng, gender)
        return people[key]

    def make(kind):
        if kind == "phone":
            return values.phone(rng)
        if kind == "nid":
            return values.nid(rng, birth_year)
        if kind == "brn":
            return values.birth_registration(rng, birth_year)
        if kind in ("tin", "passport"):
            return getattr(values, kind)(rng)
        if kind == "account":
            return values.bank_account(rng)
        if kind in ("address", "amount", "date"):
            return getattr(values, kind)(rng, form)
        return LOOKALIKES[kind](rng)

    for match in PLACEHOLDER.finditer(template):
        text += template[pos : match.start()]
        pos = match.end()
        kind, number = match.groups()
        label = id_type = None
        if kind == "gen":
            value = "র" if text[-1] in BANGLA_VOWEL_ENDINGS else "ের"
        elif kind in ADDRESS_WORD:
            value = ADDRESS_WORD[kind][form][who("p" + number)["gender"] == "f"]
        elif kind in ("name", "first", "father", "mother"):
            if kind in ("name", "first"):
                person, part = who("p" + number), "first_" if kind == "first" else ""
            else:
                person, part = who(kind, "m" if kind == "father" else "f"), ""
            value = person[part + ("bangla" if form == "bangla" else "latin")]
            value = value.lower() if lower else value.upper() if upper else value
            label = "PERSON"
        else:
            key = kind + number
            if key not in made:
                made[key] = make(kind)
                if lower and kind == "address":
                    made[key] = made[key].lower()
                if digits == "bangla" and kind not in KEEP_WESTERN:
                    made[key] = values.to_bangla_digits(made[key])
            value = made[key]
            label, id_type = LABELLED.get(kind, (None, None))
        if label:
            span = {"start": len(text), "end": len(text) + len(value), "label": label, "text": value}
            if id_type:
                span["id_type"] = id_type
            spans.append(span)
        text += value
    return text + template[pos:], spans


def build(seed=SEED):
    """All records, before any hand check marks."""
    records = []
    for form, templates in TEMPLATES.items():
        for t, (document_type, domain, template) in enumerate(templates):
            for k in range(PER_TEMPLATE):
                rng = random.Random(f"{seed}/{form}/{t}/{k}")
                # Bangla script texts use Bangla digits in 4 of 7 fills, Western digits in the rest.
                digits = "bangla" if form == "bangla" and k % 7 < 4 else "western"
                text, spans = fill(template, form, digits, document_type, rng)
                records.append(
                    {
                        "id": f"bd-{len(records) + 1:04d}",
                        "language": "en" if form == "english" else "bn",
                        "style": "romanised" if form == "banglish" else "native",
                        "form": form,
                        "digits": digits,
                        "domain": domain,
                        "document_type": document_type,
                        "pii_free": not spans,
                        "text": text,
                        "spans": spans,
                        "template": f"{form}-{t + 1:02d}",
                        "origin": "machine_generated",
                        "human_checked": False,
                    }
                )
    return records


def apply_marks(records, marks):
    """Copy the reviewer's marks onto the records. A mark only counts if the text has not changed since."""
    by_id = {r["id"]: r for r in records}
    for mark in marks:
        record = by_id.get(mark["id"])
        if record and record["text"] == mark["text"] and len(mark["spans_ok"]) == len(record["spans"]):
            record["human_checked"] = True
            record["human_check"] = {k: mark[k] for k in ("spans_ok", "span_missing", "reads_unnatural", "note")}
    return records


def card_count_line(records):
    checked = [r for r in records if r["human_checked"]]
    clean = [
        r
        for r in checked
        if all(r["human_check"]["spans_ok"]) and not r["human_check"]["span_missing"] and not r["human_check"]["reads_unnatural"]
    ]
    return (
        f"**Hand checked: {len(checked)} of {len(records)} texts.** Of the checked texts, {len(clean)} had no problem marked. "
        f"The other {len(records) - len(checked)} are machine generated and unchecked."
    )


def main():
    records = build()
    if MARKS.exists():
        apply_marks(records, json.loads(MARKS.read_text(encoding="utf-8"))["marks"])
    DATA.parent.mkdir(exist_ok=True)
    with DATA.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    line = card_count_line(records)
    if CARD.exists():
        card = CARD.read_text(encoding="utf-8")
        CARD.write_text(
            re.sub(r"(<!-- checked -->\n).*?(\n<!-- /checked -->)", lambda m: m.group(1) + line + m.group(2), card, flags=re.S),
            encoding="utf-8",
        )
    print(f"wrote {len(records)} texts to {DATA.relative_to(ROOT)}")
    print(line)


if __name__ == "__main__":
    main()
