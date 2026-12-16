"""Normalise Taiwanese county/city and township/district names to current official spelling."""
from __future__ import annotations

import re
import unicodedata
from typing import NamedTuple, Optional

from ._areas import AREAS

__all__ = ["AREAS", "Area", "clean", "normalize_county", "parse"]


class Area(NamedTuple):
    county: str
    town: Optional[str]

    @property
    def full(self) -> str:
        return self.county + (self.town or "")


# Former county/city names -> current. 2010-12-25 and 2014-12-25 reorganisations.
_OLD_COUNTIES = {
    "臺北縣": "新北市",
    "臺中縣": "臺中市",
    "臺南縣": "臺南市",
    "高雄縣": "高雄市",
    "桃園縣": "桃園市",
}
_COUNTIES = {**{c: c for c in AREAS}, **_OLD_COUNTIES}
# Counties whose townships (鄉/鎮/市) all became districts (區).
_REORGANISED = set(_OLD_COUNTIES.values())


def _aliases(county: str) -> dict:
    towns = AREAS[county]
    table = {t: t for t in towns}
    if county in _REORGANISED:
        for t in towns:
            for suffix in "鄉鎮市":
                table.setdefault(t[:-1] + suffix, t)
    if county == "彰化縣":
        table["員林鎮"] = "員林市"  # 2015
    if county == "苗栗縣":
        table["頭份鎮"] = "頭份市"  # 2015
    if county == "高雄市":
        table["三民鄉"] = "那瑪夏區"  # renamed 2008; 三民區 is a different district
    if county == "臺南市":
        table["中區"] = table["西區"] = "中西區"  # merged 2004
    return table


_TOWNS = {c: _aliases(c) for c in AREAS}


def clean(text: str) -> str:
    """NFKC-fold, drop all whitespace (including U+3000) and unify 台 to 臺."""
    return "".join(unicodedata.normalize("NFKC", text or "").split()).replace("台", "臺")


def normalize_county(name: str) -> Optional[str]:
    """Return the current county/city for an exact (current or former) name."""
    return _COUNTIES.get(clean(name))


def _town_prefix(county: str, rest: str) -> Optional[str]:
    table = _TOWNS[county]
    for size in (4, 3, 2):
        if rest[:size] in table:
            return table[rest[:size]]
    return None


def parse(text: str) -> Optional[Area]:
    """Parse an area name or the start of an address.

    A leading postal code and 臺灣省/臺灣 are ignored. ``town`` is None when no
    township can be identified. A township without a county is resolved only
    when exactly one county has it. Returns None when nothing is recognised.
    """
    s = re.sub(r"^(\d{3,6})?(臺灣省?|福建省)?", "", clean(text))
    county = _COUNTIES.get(s[:3])
    if county:
        return Area(county, _town_prefix(county, s[3:]))
    hits = {(c, t) for c in AREAS if (t := _town_prefix(c, s))}
    return Area(*hits.pop()) if len(hits) == 1 else None
