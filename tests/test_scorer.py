"""The IndicPIIDetX scorer, on small cases worked out by hand, with this set's seven labels."""

import sys

from bdpii.generate import ROOT
from bdpii.report import VIEW

sys.path.insert(0, str(ROOT / "third_party" / "indicpiidetx"))
import score as indic  # noqa: E402

TEXT = "Rahim, NID 1234567890, call 01712345678"
GOLD = [
    {
        "id": "a",
        "text": TEXT,
        "pii_free": False,
        "spans": [
            {"start": 0, "end": 5, "label": "PERSON"},
            {"start": 11, "end": 21, "label": "NATIONAL_ID", "id_type": "nid"},
            {"start": 28, "end": 39, "label": "PHONE"},
        ],
    },
    {"id": "b", "text": "Order 1234567890 on 12/03/2025", "pii_free": True, "spans": []},
]


def run(spans_a, spans_b=()):
    return indic.score(GOLD, [{"id": "a", "spans": spans_a}, {"id": "b", "spans": list(spans_b)}], VIEW, bootstrap=0)


def test_view_is_the_seven_labels():
    assert VIEW.split(",") == ["PERSON", "PHONE", "ADDRESS", "BANK_ACCOUNT", "PASSPORT", "NATIONAL_ID", "TAX_ID"]


def test_perfect_prediction():
    r = run([{"start": s["start"], "end": s["end"], "label": s["label"]} for s in GOLD[0]["spans"]])
    assert r["overlap_typed"]["f1"] == r["exact_typed"]["f1"] == 1.0
    assert r["pii_free"]["flagged"] == 0


def test_wrong_label_counts_only_when_labels_are_ignored():
    r = run([{"start": 11, "end": 21, "label": "PHONE"}])
    assert r["overlap_typed"]["tp"] == 0 and r["overlap_untyped"]["tp"] == 1


def test_partial_overlap_is_a_hit_but_not_an_exact_one():
    r = run([{"start": 28, "end": 35, "label": "PHONE"}])
    assert r["overlap_typed"]["tp"] == 1 and r["exact_typed"]["tp"] == 0
    assert r["overlap_typed"]["p"] == 1.0 and r["overlap_typed"]["r"] == round(1 / 3, 4)


def test_two_pieces_of_one_span_count_once():
    r = run([{"start": 28, "end": 33, "label": "PHONE"}, {"start": 33, "end": 39, "label": "PHONE"}])
    assert r["overlap_typed"]["tp"] == 1 and r["overlap_typed"]["n_pred"] == 2


def test_look_alike_text_is_flagged_by_an_id_label_but_not_by_a_date_label():
    assert run([], [{"start": 6, "end": 16, "label": "NATIONAL_ID"}])["pii_free"]["flagged"] == 1
    assert run([], [{"start": 20, "end": 30, "label": "DATE"}])["pii_free"]["flagged"] == 0  # DATE is outside the view
    assert run([], [{"start": 6, "end": 16, "label": "OTHER:US_DRIVER_LICENSE"}])["pii_free"]["flagged"] == 1  # a tool's own label


def test_id_type_recall():
    r = run([{"start": 11, "end": 21, "label": "NATIONAL_ID"}])
    assert r["id_type_recall"] == {"NATIONAL_ID:nid": {"recall": 1.0, "n": 1}}
