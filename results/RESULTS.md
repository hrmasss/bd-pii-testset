| Detector | Texts | P | R | F1 | F1 Bangla | F1 English | F1 Banglish | Found, any label | Look-alike texts flagged |
|---|---|---|---|---|---|---|---|---|---|
| Regex baseline (this repo) | 756 | 0.911 | 0.483 | 0.631 | 0.613 | 0.627 | 0.660 | 0.510 | 23 of 210 |
| banglakit | 756 | 0.909 | 0.371 | 0.527 | 0.515 | 0.511 | 0.561 | 0.388 | 23 of 210 |
| Presidio | 756 | 0.394 | 0.421 | 0.407 | 0.254 | 0.596 | 0.341 | 0.630 | 130 of 210 |
| GLiNER multi PII | 756 | 0.666 | 0.869 | 0.754 | 0.793 | 0.786 | 0.661 | 0.877 | 112 of 210 |
| openai/privacy-filter | 756 | 0.442 | 0.592 | 0.506 | 0.520 | 0.595 | 0.378 | 0.870 | 163 of 210 |
