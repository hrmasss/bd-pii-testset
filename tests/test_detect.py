"""The regex baseline and the clean-up applied to every detector's output."""

from bdpii import detect

run, _ = detect.regex()


def found(text):
    return [(text[s["start"] : s["end"]], s["label"]) for s in detect.tidy(text, run(text))]


def test_regex_baseline_shapes():
    assert found("call 01712-345678 or +8801912345678") == [("01712-345678", "PHONE"), ("+8801912345678", "PHONE")]
    assert found("মোবাইল ০১৭১২৩৪৫৬৭৮ এ") == [("০১৭১২৩৪৫৬৭৮", "PHONE")]
    assert found("NID ১২৩ ৪৫৬ ৭৮৯০") == [("১২৩ ৪৫৬ ৭৮৯০", "NATIONAL_ID")]
    assert found("19901234567890123, 123456789012, AB1234567") == [
        ("19901234567890123", "NATIONAL_ID"),
        ("123456789012", "TAX_ID"),
        ("AB1234567", "PASSPORT"),
    ]
    assert found("a/c 1234-5678-90123 and 12345678901234") == [("1234-5678-90123", "BANK_ACCOUNT"), ("12345678901234", "BANK_ACCOUNT")]


def test_regex_baseline_leaves_other_numbers_alone():
    assert found("ORD-12345678, INV-2025-00123, 12/03/2025, Tk. 1,25,000, 999, 16263, 1234567") == []


def test_tidy_trims_joins_and_drops_overlaps():
    text = "name  Abdul Karim here"
    assert detect.tidy(text, [(5, 11, "PERSON", 0.9), (12, 17, "PERSON", 0.8)]) == [{"start": 6, "end": 17, "label": "PERSON"}]
    assert detect.tidy(text, [(6, 17, "PERSON", 0.9), (6, 11, "ADDRESS", 0.5)]) == [{"start": 6, "end": 17, "label": "PERSON"}]
