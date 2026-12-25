# Where the number formats come from

Checked on 25 December 2026. Every number in the set is random digits in the shape below.
No check digit is computed anywhere, because no check rule was found in a public source.
Where a shape is not confirmed by an official source, this page says so.

| Kind | Shape used in the set | How sure |
|---|---|---|
| National ID (NID) | 10, 13 or 17 digits. The 17 digit form is a birth year followed by 13 digits. | Lengths: sourced. Birth year prefix: common knowledge, no official source found. |
| Birth registration number | 17 digits: birth year, 2 digit district code, 1 digit office type, 10 more digits. | Sourced from a 2013 government presentation. Widths of the last parts are not stated there. |
| TIN (e-TIN) | 12 digits. | Sourced. |
| Mobile number | `01`, one digit from 3 to 9, then 8 digits. Sometimes with `+88` or `+880` in front. | Sourced, secondary. |
| Passport number | 9 characters: two letters and 7 digits, or one letter and 8 digits. | Not confirmed. |
| Bank account number | 13 to 17 digits. | Length range sourced, secondary. Each bank has its own layout. |

## National ID

- Lengths. The UK Home Office note on Bangladeshi documents says the identity number on the card
  "can be 10, 13 or 17 digits long":
  [Country information note: Documentation, Bangladesh, November 2024](https://www.gov.uk/government/publications/bangladesh-country-policy-and-information-notes/country-information-note-documentation-bangladesh-november-2024-accessible).
- The smart card carries a 10 digit number. A UNICEF and UN case study says the Election Commission began
  "issuing Smart Cards with a 10-digit number" in 2016:
  [CRVSID case studies: Bangladesh, September 2023](https://unstats.un.org/legal-identity-agenda/documents/Paper/2023/CRVSID-Bangladesh.pdf).
- Not confirmed: that a 17 digit NID is the birth year followed by the old 13 digit number, and what the
  13 digits encode. Both are widely repeated, but no Election Commission document was found. The set uses
  the birth year prefix and random digits for the rest. The first digit of a 10 or 13 digit number is never 0
  here. That is a choice, not a rule.
- 10 digit numbers are sometimes written in groups, `123 456 7890`, as printed on the smart card. This
  grouping is from memory of the card, not from a source.

## Birth registration number

- 17 digits, laid out as year of birth, district code, office type (called RMO), two more area codes and a
  sequential number. Source: slide "How to create BRN" in
  [Birth and Death Registration in Bangladesh](https://www.sesric.org/imgs/news/Image/829-s4-presentation-bangladesh.pdf),
  a 2013 presentation by the Secretary of the Planning Division. The slide lists the office type digits:
  1, 2, 3, 5, 7, 8, 9 and 0.
- The slide does not give the width of each part after the office type. The set uses the 4 digit year, a
  random 2 digit district code (not checked against the real list of codes), one office type digit from the
  slide, and 10 random digits.
- The Canadian Immigration and Refugee Board quotes Bangladeshi missions asking for the "17-digit birth
  registration number": [response BGD202460.E](https://irb-cisr.gc.ca/en/country-information/rir/Pages/index.aspx?doc=459131&pls=1).

## TIN

- 12 digits since 1 July 2013, replacing the older 10 digit TIN. The National Board of Revenue's notice on
  the e-TIN site says so in Bangla. It is quoted in full, with a translation, in
  [LookupTax: Bangladesh tax ID guide](https://lookuptax.com/docs/tax-identification-number/bangladesh-tax-id-guide),
  which also states that NBR publishes no check digit rule and no structure for the 12 digits.
- Only the 12 digit form is used. The first digit is never 0 here, which is a choice.

## Mobile number

- National format `01X` plus 8 digits, where X is the operator digit. Country code +880, trunk prefix 0.
  Operator digits 3 to 9 are in use, 0 and 2 are spare, and 1 belonged to an operator that closed in 2016.
  Source: [Wikipedia: Telephone numbers in Bangladesh](https://en.wikipedia.org/wiki/Telephone_numbers_in_Bangladesh),
  which cites the regulator's National Numbering Plan 2017. The plan itself was not read.
- Written forms in the set: `01712345678`, `01712-345678`, `+8801712345678`, `+880 1712-345678`.

## Passport number

- Not confirmed. No official description of the Bangladeshi passport number was found. The international
  standard, [ICAO Doc 9303](https://www.icao.int/publications/doc-series/doc-9303), allows up to 9 characters.
- The set uses two shapes, both 9 characters: two capital letters and 7 digits, and one capital letter and
  8 digits. The same two shapes are used, also marked unverified, in
  [banglakit's notes](https://github.com/Iamsdt/banglakit/blob/main/docs/pii.md).
- The letters I, O and Q are left out so they are not confused with digits. That is a choice.

## Bank account number

- Bangladesh has no single national account number format. The US Social Security Administration's payment
  manual gives the length for transfers over the Bangladesh Electronic Funds Transfer Network as 13 to 17
  digits: [POMS GN 02402.390](https://secure.ssa.gov/poms.nsf/lnx/0202402390).
- The set uses 13 to 17 random digits, one in five written in groups with hyphens. The grouping is not any
  bank's real layout.

## Names, places and look-alikes

- Names are common Bangladeshi given names and family names, written from general knowledge and paired at
  random. No list of real people was used.
- Addresses join a real area, city, upazila or district with a random house and road number or a common
  village name. Postcodes are given only for nine areas of Dhaka and were written from memory. They were
  not checked against the Bangladesh Post Office list.
- Look-alikes (order, invoice, tracking, ticket, transaction and prize bond numbers, amounts, dates) are
  random. The short numbers 999, 333 and 16263 are public government helplines.
