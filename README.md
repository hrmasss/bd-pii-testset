# bd-pii-testset

A test set of Bangladeshi text with personal data in it, and one table showing how existing detectors do
on it. It is a test set only. There is no new detector here.

- 756 short texts: 252 in Bangla script, 252 in English, 252 in Banglish (Bangla typed in Latin letters).
- Bangladeshi formats: national ID, birth registration number, TIN, mobile number, passport, bank account,
  names and addresses. Numbers appear in Western digits and in Bangla digits.
- Look-alikes that are not personal data: order numbers, tracking numbers, amounts, dates. 210 texts hold
  only look-alikes.
- Every identity is invented. All numbers are random.

**The set is machine generated and not yet hand checked.** The [dataset card](DATASET_CARD.md) says how
many texts a native reader has checked so far, what the labels mean and what the limits are.
[SOURCES.md](SOURCES.md) says where each number format comes from and which ones are not confirmed.

## Quick start

Needs [uv](https://docs.astral.sh/uv/). The core has no dependencies beyond Python 3.12.

```bash
uv sync
uv run python -m bdpii.check       # checks the data file and prints the counts
uv run python -m bdpii.generate    # rebuilds data/bd_pii.jsonl from the seed, byte for byte
uv run pytest -q
```

The data is one JSON object per line in `data/bd_pii.jsonl`, in the format of
[IndicPIIDetX](https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX):

```python
import json

records = [json.loads(line) for line in open("data/bd_pii.jsonl", encoding="utf-8")]
```

## Scoring your own detector

Write one line per text to a file, `{"id": "bd-0001", "spans": [{"start": 0, "end": 6, "label": "PERSON"}]}`,
then score it with the IndicPIIDetX scorer on this set's seven labels:

```bash
python third_party/indicpiidetx/score.py --gold data/bd_pii.jsonl --pred my_predictions.jsonl \
  --view PERSON,PHONE,ADDRESS,BANK_ACCOUNT,PASSPORT,NATIONAL_ID,TAX_ID
```

## Results

<!-- results -->
| Detector | Texts | P | R | F1 | F1 Bangla | F1 English | F1 Banglish | Found, any label | Look-alike texts flagged |
|---|---|---|---|---|---|---|---|---|---|
| Regex baseline (this repo) | 756 | 0.911 | 0.483 | 0.631 | 0.613 | 0.627 | 0.660 | 0.510 | 23 of 210 |
| banglakit | 756 | 0.909 | 0.371 | 0.527 | 0.515 | 0.511 | 0.561 | 0.388 | 23 of 210 |
| Presidio | 756 | 0.394 | 0.421 | 0.407 | 0.254 | 0.596 | 0.341 | 0.630 | 130 of 210 |
| GLiNER multi PII | 756 | 0.666 | 0.869 | 0.754 | 0.793 | 0.786 | 0.661 | 0.877 | 112 of 210 |
| openai/privacy-filter | 756 | 0.442 | 0.592 | 0.506 | 0.520 | 0.595 | 0.378 | 0.870 | 163 of 210 |
<!-- /results -->

How to read it:

- P, R and F1 count a prediction as right when it overlaps a labelled value and has the same label. Each
  labelled value can be matched once, so a tool that reports one address in three pieces gets one hit and
  two false alarms.
- "Found, any label" is recall when the label is ignored. It is the fairer column for tools that have no
  label for, say, a TIN.
- "Look-alike texts flagged" is how many of the 210 texts with no personal data got at least one prediction.
- A tool's label with no match among the seven (Presidio's `US_DRIVER_LICENSE`, for one) is kept under the
  tool's own name. It counts in "Found, any label" and as a flag on a look-alike text. Date labels are the
  exception: dates are not labelled in this set, so date predictions are left out of all scoring.
- The regex baseline was written for this set, with the generator's number shapes in view. Its high scores on numbers
  show that the shapes are regular, not that regexes solve the problem. It finds no names and no addresses.
- Azure AI Language and a prompted LLM are not in the table. Both need paid keys.
- Only GLiNER, which takes the label names as prompts, and the two rule based tools can name a national ID.
  Presidio and privacy-filter have no such label, so their P, R and F1 are held down by design. Read their
  "Found, any label" column.
- These are scores on template based, unchecked text. See the limits in the dataset card.

Per label numbers, exact match scores and confidence intervals are in `results/scores/`.

### The commands that produced the table

```bash
uv sync --group detectors
uv pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_lg-3.8.0/en_core_web_lg-3.8.0-py3-none-any.whl
# banglakit is not on PyPI (checked 25 December 2026). This builds it from source and needs a Rust toolchain.
uv pip install "banglakit @ git+https://github.com/Iamsdt/banglakit@e013d99211"

uv run python -m bdpii.detect regex
uv run --group detectors python -m bdpii.detect banglakit
uv run --group detectors python -m bdpii.detect presidio
uv run --group detectors python -m bdpii.detect gliner
uv run --group detectors python -m bdpii.detect privacy_filter
uv run python -m bdpii.report      # writes results/RESULTS.md, results/scores/ and the table above
```

Settings, as written in `bdpii/detect.py` and recorded next to each prediction file in
`results/predictions/*.meta.json`:

- **Regex baseline**: shapes only, no context words. Bangla digits are folded to Western digits first.
- **banglakit**: [Iamsdt/banglakit](https://github.com/Iamsdt/banglakit) at commit `e013d99211`, `scan(text)` with
  its defaults (locale `bn-BD`, every confidence level). It has no detector for names, addresses, TINs or
  bank accounts.
- **Presidio**: presidio-analyzer 2.2.366 with its default English recognisers, language `en`, default
  threshold, spaCy 3.8.21 with `en_core_web_lg` 3.8.0.
- **GLiNER**: `urchade/gliner_multi_pii-v1` at revision `1fcf13e8`, gliner 0.2.31, threshold 0.5, eight
  prompts (person, phone number, address, national id number, birth registration number, tax
  identification number, passport number, bank account number).
- **openai/privacy-filter**: revision `7ffa9a04`, through the transformers 5.27.1 token classification
  pipeline with `aggregation_strategy="simple"`, weights in bfloat16 as shipped, on CPU. Its
  `account_number` label is mapped to `BANK_ACCOUNT`. It has no label for a national ID, a TIN or a
  passport number, and reports most of them as `account_number`.

All five ran on all 756 texts, on a 6 core CPU with no GPU. The slowest, privacy-filter, took about two
minutes and 3.2 GB of memory.

On the machine that produced the table the link was slow, so the spaCy wheel and the two model files were
fetched ahead of time with a resumable downloader. The two model files were checked against the SHA-256
that Hugging Face publishes. The commands are otherwise as run.

The same clean-up is applied to every tool's output: spaces are trimmed from span edges, of two overlapping
predictions the one with the higher score is kept, and same-label predictions separated only by spaces are
joined.

## The hand check

The review page shows one text at a time with its labelled values. Mark each value right or wrong, tick
the boxes if a value is missing or the text does not read like a Bangladeshi wrote it, and export the marks.

```bash
python3 -m http.server 41200 --bind 127.0.0.1
# open http://127.0.0.1:41200/review/
```

Keys: `1` to `9` flip a value to wrong, `m` and `u` tick the two boxes, `Enter` saves and moves on. Marks
stay in the browser until you press "Export marks". Save the exported file as `review/marks.json`, then:

```bash
uv run python -m bdpii.generate    # applies the marks and updates the count in the dataset card
```

A mark only counts while the text it was made on is unchanged.

## What is where

| Path | What |
|---|---|
| `data/bd_pii.jsonl` | the test set |
| `bdpii/templates.py` | the 108 carrier texts |
| `bdpii/values.py` | invented names, addresses, numbers and look-alikes |
| `bdpii/generate.py` | fills the templates from one seed, applies review marks |
| `bdpii/check.py` | format checks on the data file |
| `bdpii/detect.py` | regex baseline and the adapters for the four detectors |
| `bdpii/report.py` | scores the predictions and writes the table |
| `third_party/indicpiidetx/score.py` | the IndicPIIDetX scorer, unchanged |
| `review/index.html` | the hand check page |
| `results/` | predictions, scores and the table |

## Licence and credit

Code is MIT, see `LICENSE`. Data is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `data/LICENCE.md`.

The data format, label names, labelling rules and scorer are from
[IndicPIIDetX](https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX) v0.1 by Deepak Anandh, Sudalai
Rajkumar and Sairaam Varadarajan (CobuildX AI), CC BY 4.0, DOI
[10.57967/hf/11457](https://doi.org/10.57967/hf/11457). `third_party/indicpiidetx/score.py` is their file,
unchanged, under their licence.
