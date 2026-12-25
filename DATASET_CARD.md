# Dataset card: bd-pii-testset

A small test set for tools that find personal data in Bangladeshi text. It is for testing only.
It is too small and too regular to train on.

## Status

<!-- checked -->
**Hand checked: 0 of 756 texts.** Of the checked texts, 0 had no problem marked. The other 756 are machine generated and unchecked.
<!-- /checked -->

The line above is rewritten by `uv run python -m bdpii.generate` from the reviewer's marks.

Every text was written by a machine. The carrier sentences were written by an AI model (Claude), as
templates, and filled in by code. Until a text is hand checked by a native reader, its record says
`"origin": "machine_generated", "human_checked": false`. Treat unchecked texts as a draft: the labels are
exact by construction, but nobody has yet confirmed that the Bangla and the Banglish read as a Bangladeshi
would write them.

**Every identity is invented.** Names are common given names and family names paired at random. All numbers
are random digits. Any match with a real person, an issued ID number, a phone number in use or a real
address is a coincidence. Do not use any value in this set to contact or identify anyone.

## What is in it

The counts below are printed by `uv run python -m bdpii.check`.

| | Bangla script | English | Banglish | Total |
|---|---|---|---|---|
| Texts | 252 | 252 | 252 | 756 |
| of which look-alikes only | 70 | 70 | 70 | 210 |

Banglish is Bangla typed in Latin letters, as in everyday chat.

| Label | `id_type` | What | Values |
|---|---|---|---|
| `PERSON` | | a person's name | 553 |
| `PHONE` | | a mobile number | 259 |
| `ADDRESS` | | a postal address | 119 |
| `NATIONAL_ID` | `nid` | national ID number | 140 |
| `NATIONAL_ID` | `birth_registration` | birth registration number | 63 |
| `TAX_ID` | `tin` | taxpayer identification number | 63 |
| `PASSPORT` | | passport number | 63 |
| `BANK_ACCOUNT` | | bank account number | 112 |

- 1,372 labelled values in all.
- Digits: of the 252 Bangla script texts, 144 write their numbers in Bangla digits (০১২৩) and 108 in Western
  digits. English and Banglish texts use Western digits. Every kind of number appears in both.
- Document types: 525 chats and SMS, 84 forms, 84 support chats, 63 emails and letters. Banglish has chats
  and support chats only, because that is where people write it.
- Texts are short: 66 to 307 characters.
- Look-alikes are values that look like an ID and are not: order, invoice, tracking, ticket and transaction
  numbers, prize bond numbers, amounts of money, dates and public helplines. They are never labelled. 210
  texts hold only look-alikes (`pii_free: true`), so anything a detector reports there is a false alarm.
  Some look-alikes have exactly the shape of an ID: a 10 digit order number looks like a smart card NID, and
  a tracking number of two letters and seven digits looks like a passport number.

## Format

The format is that of [IndicPIIDetX](https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX), with a few
fields added. One JSON object per line in `data/bd_pii.jsonl`:

```json
{"id": "bd-0006", "language": "bn", "style": "native", "form": "bangla", "digits": "western",
 "domain": "personal", "document_type": "chat_sms", "pii_free": false,
 "text": "শারমিন আপা, আমার নতুন নাম্বার +880 1636-662106। আগেরটা আর চালু নাই, এটায় কল দিয়েন।",
 "spans": [{"start": 0, "end": 6, "label": "PERSON", "text": "শারমিন"},
           {"start": 30, "end": 46, "label": "PHONE", "text": "+880 1636-662106"}],
 "template": "bangla-01", "origin": "machine_generated", "human_checked": false}
```

- `start` and `end` are Python string indices (Unicode code points), end exclusive: `text[start:end] == span.text`.
- `form` is `bangla`, `english` or `banglish`. `language` and `style` say the same in IndicPIIDetX's terms:
  Banglish is `bn` with style `romanised`.
- `digits` is the digit script of the filled-in values: `bangla` or `western`.
- `template` names the carrier text the record was made from. Seven records share each template.
- After a hand check a record has `"human_checked": true` and a `human_check` object with the reviewer's
  marks: `spans_ok` (one true or false per span), `span_missing`, `reads_unnatural` and `note`.

## Labelling rules

The seven labels are a subset of IndicPIIDetX's 27, and its rules apply:

- Case endings and postpositions are outside the span: [রোকেয়া বেগম]ের, [রহিম]কে, [Rahim] er.
- Titles and forms of address are outside: জনাব, স্যার, ভাই, আপা, sir, vai, apu.
- `মোঃ`, `Md.`, `মোছাঃ` and `Mst.` are inside the span. In Bangladesh they are written as part of the name on
  ID cards. This is a choice made for this set.
- Field labels are outside: `NID No: [1234567890]`.
- Every occurrence of a repeated value is a span.
- An address is one span, from house or village to city or district, with the postcode if there is one.

Different from IndicPIIDetX: dates and amounts of money are never labelled here, also when they belong to a
person's transaction. Score with the seven labels only (the commands in the README do this), so a detector
that reports a date as a date is neither right nor wrong.

## How it was built

1. 108 carrier texts were written, 36 for each form, in everyday registers: chats, SMS, forms, support
   chats, emails. The Banglish texts were written as Banglish. They are not transliterated from the Bangla
   ones by software. See `bdpii/templates.py`.
2. Each carrier text is filled seven times with invented values. See `bdpii/values.py`. Because the code
   places every value, the span offsets are exact.
3. The number shapes come from public descriptions. Each is cited in [SOURCES.md](SOURCES.md), which also
   says which shapes are not confirmed.
4. Everything is driven by one seed. `uv run python -m bdpii.generate` writes the same file again.

## Limits

- **Not yet hand checked.** See Status. The Banglish is the part most likely to need fixes.
- **Template based.** There are 108 carrier texts. A detector meets each sentence seven times with
  different values, so the 756 texts are less varied than 756 real messages. Scores here are a floor test
  ("does the tool know these formats at all"), not a measure of how it does on real text.
- **One author.** One AI model wrote all carrier texts. Real Banglish spelling varies far more from
  person to person.
- **Names.** Name parts are paired at random. Some pairs may read as unusual to a native reader, and by
  chance some pairs are the names of real people, as with any common name.
- **Number formats.** The passport number layout is not confirmed by an official source. Nor is the birth
  year at the start of a 17 digit NID. No check digits are computed. Passport numbers in Bangla script
  texts get Bangla digits after a Latin letter (`A০১২৩৪৫৬৭৮`), which is rare in real writing.
- **Seven kinds of value only.** Emails, dates of birth, card numbers and other personal data are not in
  the set.
- **Short texts.** Nothing longer than 307 characters.

## Licence and credit

- Data (`data/`, the texts in `bdpii/templates.py`, this card): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Code: MIT, see `LICENSE`.
- The format, the label names, the labelling rules and the scorer in `third_party/indicpiidetx/score.py`
  come from IndicPIIDetX v0.1 by Deepak Anandh, Sudalai Rajkumar and Sairaam Varadarajan (CobuildX AI),
  CC BY 4.0, DOI [10.57967/hf/11457](https://doi.org/10.57967/hf/11457). The scorer is included unchanged.
  This set is not part of IndicPIIDetX and is not endorsed by its authors.
