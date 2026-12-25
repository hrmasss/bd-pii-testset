"""Format checks on the committed data file, and that the generator still reproduces it."""

import json
import random

from bdpii import check, generate, values


def test_data_file_is_sound():
    assert check.problems(check.read()) == []


def test_generator_reproduces_the_data_file():
    records = generate.build()
    if generate.MARKS.exists():
        generate.apply_marks(records, json.loads(generate.MARKS.read_text(encoding="utf-8"))["marks"])
    assert records == check.read()


def test_card_states_how_many_texts_are_checked():
    assert generate.card_count_line(check.read()) in generate.CARD.read_text(encoding="utf-8")


def test_checker_catches_a_shifted_span_and_a_wrong_shape():
    records = generate.build()[:1] * 600
    broken = json.loads(json.dumps(records[0]))
    broken["spans"][0]["start"] += 1
    assert any("offsets" in p for p in check.problems([broken]))
    broken = json.loads(json.dumps(records[0]))
    phone = next(s for s in broken["spans"] if s["label"] == "PHONE")
    broken["text"] = broken["text"].replace(phone["text"], "0" * len(phone["text"]))
    phone["text"] = "0" * len(phone["text"])
    assert any("shape" in p for p in check.problems([broken]))


def test_fill_puts_bangla_endings_outside_the_name():
    text, spans = generate.fill("{name}{gen} বই, {name}কে দাও", "bangla", "bangla", "chat_sms", random.Random(1))
    name = spans[0]["text"]
    ending = "র" if name[-1] in generate.BANGLA_VOWEL_ENDINGS else "ের"
    assert text == f"{name}{ending} বই, {name}কে দাও"
    assert [text[s["start"] : s["end"]] for s in spans] == [name, name]


def test_marks_only_apply_to_an_unchanged_text():
    records = generate.build()[:2]
    marks = [
        {
            "id": r["id"],
            "text": r["text"],
            "spans_ok": [True] * len(r["spans"]),
            "span_missing": False,
            "reads_unnatural": False,
            "note": "",
        }
        for r in records
    ]
    marks[1]["text"] += " edited"
    generate.apply_marks(records, marks)
    assert [r["human_checked"] for r in records] == [True, False]
    assert "Hand checked: 1 of 2 texts" in generate.card_count_line(records)


def test_number_helpers():
    assert values.lakh_commas(125000) == "1,25,000"
    assert values.lakh_commas(950) == "950"
    assert values.to_bangla_digits("01712-345678") == "০১৭১২-৩৪৫৬৭৮"
    assert values.to_western_digits("৳১,২০০") == "৳1,200"
