# tc-open-data-utils

Small, dependency-free Python rules for cleaning and safely publishing public statistics.

| Module | What it does |
|---|---|
| `tw_area_norm` | Normalises Taiwan county/city and 368 township/district names: 台/臺, full-width spaces, renamed and merged areas. |
| `au_lga_postcode` | Splits South Australian postcode counts across the 74 council areas by population weight. |
| `public_deid_guard` | Masks small cells and scans files for business numbers, ABN, ACN, email and company suffixes. |

Python 3.9 or later.

```sh
pip install .            # or: pip install -e ".[test]" && pytest
```

## Taiwan area names

```python
from tw_area_norm import parse, normalize_county

parse("台中市 東　區").full      # '臺中市東區'
parse("台北縣板橋市").full       # '新北市板橋區'
parse("高雄縣三民鄉").full       # '高雄市那瑪夏區'
parse("中正區")                  # None: more than one city has it
normalize_county("桃園縣")       # '桃園市'
```

Names are mapped to today's areas regardless of the record date. Output uses 臺. `parse` reads only
the start of a string; it is not a full address parser, and village-level changes are not covered.

## South Australia postcode to council area

```python
from au_lga_postcode import lookup, allocate

lookup("5008")                   # two council areas with their population shares
r = allocate({"5000": 10, "5008": 100, "9999": 3})
r.by_lga                         # {lga_code: count, ...}, may be fractional
r.unknown, r.is_lower_bound      # (3.0, True)
r.note                           # 'Lower bound: 3 of 113 records have an unknown area ...'
```

Limits:

- Weights use ABS Census 2021 population: each SA1 is placed by a point inside it. They describe where
  residents live, not where businesses or events are.
- 74 areas are listed; 70 have an ABS code. ABS code 49399 is reported as `Unincorporated SA`.
- Fractional results are estimates. Do not present them as observed counts.

## De-identification checks

```python
from public_deid_guard import suppress, suppress_rows, scan_text

suppress(4)                      # '<5'
suppress(2, threshold=3)         # '<3'
suppress_rows([{"n": 2, "amount": 900}], "n", ["amount"])
scan_text(open("out.csv", encoding="utf-8").read())
```

```sh
python -m public_deid_guard ./publish_dir      # exit status 1 if anything is found
```

The scanner is a safety net, not proof of anonymity:

- It does not detect personal names, street addresses or phone numbers.
- Every standalone 8-digit number is reported, including `YYYYMMDD` dates. `--strict-ban` keeps only
  checksum-valid ones.
- ABN and ACN matches must pass their checksum. Company suffix matching covers common forms only.
- Only text file types are scanned; check spreadsheets, PDFs and databases separately.
- Small-cell masking does not do complementary suppression. Check that totals cannot reveal a masked cell.

## Feedback and contributing

- Source and downloads: https://github.com/Kai2008114/tc-open-data-utils
- Bugs and enhancement requests: [GitHub issues](https://github.com/Kai2008114/tc-open-data-utils/issues)
- How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reports (not in public issues): [SECURITY.md](SECURITY.md)
- Changes per release: [CHANGELOG.md](CHANGELOG.md)

## Licence and citation

Code: MIT (`LICENSE`). Data tables: CC BY 4.0, with upstream terms preserved (`DATA-LICENSE.md`).

Cite as:

> TaiwanCapex, *tc-open-data-utils*, https://taiwancapex.com/terms#open-sites
