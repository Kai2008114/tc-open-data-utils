"""Pre-publication checks for public statistics: small-cell suppression and identifier scanning."""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Iterable, List, NamedTuple, Sequence

__all__ = ["Finding", "suppress", "suppress_rows", "scan_text", "scan_paths",
           "valid_tw_ban", "valid_abn", "valid_acn"]


# ---- small-cell suppression -------------------------------------------------

def suppress(n, threshold: int = 5, *, hide_zero: bool = False):
    """Return ``'<threshold'`` for counts from 1 to threshold-1 (and 0 if hide_zero)."""
    if threshold < 2:
        raise ValueError("threshold must be at least 2")
    if n is None:
        return None
    if n < 0:
        raise ValueError("counts cannot be negative")
    if n < threshold and (n > 0 or hide_zero):
        return f"<{threshold}"
    return n


def suppress_rows(rows: Iterable[dict], count_key: str, dependent_keys: Sequence[str] = (),
                  threshold: int = 5) -> List[dict]:
    """Copy rows, masking small counts and blanking values derived from them.

    Does not do complementary suppression: check that totals cannot reveal a masked cell.
    """
    out = []
    for row in rows:
        new = dict(row)
        new[count_key] = suppress(row[count_key], threshold)
        if new[count_key] != row[count_key]:
            for k in dependent_keys:
                new[k] = None
        out.append(new)
    return out


# ---- identifier scanning ----------------------------------------------------

def _digits(s: str) -> List[int]:
    return [int(c) for c in s if c.isdigit()]


def valid_tw_ban(s: str) -> bool:
    """Taiwan Unified Business Number checksum (the divisible-by-5 rule in use since 2023)."""
    d = _digits(s)
    if len(d) != 8:
        return False
    total = sum(sum(divmod(a * w, 10)) for a, w in zip(d, (1, 2, 1, 2, 1, 2, 4, 1)))
    return total % 5 == 0 or (d[6] == 7 and (total + 1) % 5 == 0)


def valid_abn(s: str) -> bool:
    d = _digits(s)
    if len(d) != 11:
        return False
    d[0] -= 1
    return sum(a * w for a, w in zip(d, (10, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19))) % 89 == 0


def valid_acn(s: str) -> bool:
    d = _digits(s)
    if len(d) != 9:
        return False
    return (10 - sum(a * w for a, w in zip(d, range(8, 0, -1))) % 10) % 10 == d[8]


class Finding(NamedTuple):
    kind: str
    line: int
    value: str
    source: str = ""

    @property
    def masked(self) -> str:
        return self.value[:2] + "*" * max(len(self.value) - 2, 0)


_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
_ABN = re.compile(r"(?<![0-9.])\d{2}[ ]?\d{3}[ ]?\d{3}[ ]?\d{3}(?![0-9]|\.\d)")
_ACN = re.compile(r"(?<![0-9.])\d{3}[ ]?\d{3}[ ]?\d{3}(?![0-9]|\.\d)")
_BAN = re.compile(r"(?<![0-9.])\d{8}(?![0-9]|\.\d)")
# Suffixes need a preceding name, so prose such as "limited data" is not reported.
_SUFFIX = re.compile(
    r"(?:(?:股份)?有限[公]司|株式[会會]社)"
    r"|\b[A-Z0-9&][\w&'.-]*,? +(?:(?:Pty|PTY)\.? +(?:Ltd|LTD|Limited|LIMITED)"
    r"|(?:Co\.,? +)?(?:Ltd|LTD)|Limited|(?<!NOT )LIMITED|Inc|INC|LLC|GmbH)\b"
)


def scan_text(text: str, *, strict_ban: bool = False, source: str = "") -> List[Finding]:
    """Report likely identifiers, line by line.

    Any standalone 8-digit number is reported as a possible Taiwan business number
    (this includes YYYYMMDD dates); ``strict_ban=True`` keeps only checksum-valid ones.
    ABN and ACN candidates are always checksum-validated.
    """
    found = []
    for no, line in enumerate(text.splitlines(), 1):
        line = unicodedata.normalize("NFKC", line)

        def add(kind, m, no=no):
            found.append(Finding(kind, no, m.group().strip(), source))

        for m in _EMAIL.finditer(line):
            add("email", m)
        for m in _SUFFIX.finditer(line):
            add("company_suffix", m)
        for kind, rx, ok in (("abn", _ABN, valid_abn), ("acn", _ACN, valid_acn),
                             ("tw_ban", _BAN, valid_tw_ban if strict_ban else None)):
            for m in rx.finditer(line):
                if ok is None or ok(m.group()):
                    add(kind, m)
    return found


_TEXT_SUFFIXES = {".csv", ".tsv", ".json", ".jsonl", ".txt", ".md", ".html", ".xml", ".yml", ".yaml",
                  ".toml", ".py", ".js", ".geojson", ".svg"}


def scan_paths(paths: Iterable, *, strict_ban: bool = False) -> List[Finding]:
    """Scan files, or every text file under directories. Unreadable encodings raise."""
    found = []
    for p in map(Path, paths):
        if not p.exists():
            raise FileNotFoundError(p)
        files = [p] if p.is_file() else sorted(
            f for f in p.rglob("*") if f.is_file() and f.suffix.lower() in _TEXT_SUFFIXES
            and not any(part.startswith(".") or part == "__pycache__" for part in f.relative_to(p).parts))
        for f in files:
            found += scan_text(f.read_text(encoding="utf-8-sig"), strict_ban=strict_ban, source=str(f))
    return found
