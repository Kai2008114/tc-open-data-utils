"""South Australian postcode -> Local Government Area (LGA) population-weighted concordance."""
from __future__ import annotations

import csv
from collections import defaultdict
from functools import lru_cache
from importlib import resources
from typing import Dict, List, Mapping, NamedTuple, Optional, Union

__all__ = ["Allocation", "Result", "lgas", "lookup", "allocate", "UNKNOWN"]

UNKNOWN = "UNKNOWN"
# ABS code present in the concordance but not in the Data.SA council name list.
_EXTRA_NAMES = {"49399": "Unincorporated SA"}


class Allocation(NamedTuple):
    lga_code: str
    lga_name: str
    share: float


class Result(NamedTuple):
    by_lga: Dict[str, float]  # lga_code -> allocated count
    unknown: float            # count that could not be allocated
    total: float

    @property
    def is_lower_bound(self) -> bool:
        """True when some records are unallocated, so every LGA figure may be too low."""
        return self.unknown > 0

    @property
    def note(self) -> str:
        if not self.is_lower_bound:
            return "All records allocated."
        return (f"Lower bound: {self.unknown:g} of {self.total:g} records have an unknown area "
                "and are not included in any LGA figure.")


def _read(name: str) -> list:
    path = resources.files(__package__) / "data" / name
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@lru_cache(maxsize=None)
def lgas() -> List[tuple]:
    """(lga_name, lga_code) pairs; lga_code is '' for areas without an ABS code."""
    return [(r["lga_name"], r["lga_code"]) for r in _read("sa_lga.csv")]


@lru_cache(maxsize=None)
def _table() -> dict:
    names = {code: name for name, code in lgas() if code}
    names.update(_EXTRA_NAMES)
    out = defaultdict(list)
    for r in _read("sa_poa_lga.csv"):
        out[r["postcode"]].append(Allocation(r["lga_code"], names[r["lga_code"]], float(r["share"])))
    return dict(out)


def lookup(postcode: Union[str, int, None]) -> List[Allocation]:
    """Allocations for a postcode, largest share first; [] if unknown."""
    pc = str(postcode if postcode is not None else "").strip()
    if pc.isdigit():
        pc = pc.zfill(4)
    return sorted(_table().get(pc, []), key=lambda a: -a.share)


def allocate(counts: Mapping[Optional[str], float]) -> Result:
    """Split per-postcode counts across LGAs by population share.

    Postcodes not in the table (including blank/None) are added to ``unknown``.
    """
    by_lga: Dict[str, float] = defaultdict(float)
    unknown = total = 0.0
    for postcode, n in counts.items():
        total += n
        rows = lookup(postcode)
        if not rows:
            unknown += n
            continue
        weight = sum(a.share for a in rows)  # absorbs 6-decimal rounding
        for a in rows:
            by_lga[a.lga_code] += n * a.share / weight
    return Result(dict(by_lga), unknown, total)
