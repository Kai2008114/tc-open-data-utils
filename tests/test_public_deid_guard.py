"""Identifier samples are synthetic and assembled at run time, so the repository scans clean."""
import pytest

from public_deid_guard import (scan_paths, scan_text, suppress, suppress_rows,
                               valid_abn, valid_acn, valid_tw_ban)
from public_deid_guard.__main__ import main

BAN = "1234" + "5675"                 # checksum-valid
BAD_BAN = "1234" + "5678"
ABN = " ".join(["51", "824", "753", "556"])   # published checksum example
ACN = " ".join(["000", "000", "019"])         # published checksum example
EMAIL = "someone" + "@" + "example.org"


def kinds(text, **kw):
    return [f.kind for f in scan_text(text, **kw)]


@pytest.mark.parametrize("n, k, out", [(0, 5, 0), (1, 5, "<5"), (4, 5, "<5"), (5, 5, 5),
                                       (2, 3, "<3"), (3, 3, 3), (None, 5, None)])
def test_suppress(n, k, out):
    assert suppress(n, k) == out


def test_suppress_options_and_errors():
    assert suppress(0, 5, hide_zero=True) == "<5"
    for bad in [(-1, 5), (3, 1)]:
        with pytest.raises(ValueError):
            suppress(*bad)


def test_suppress_rows_does_not_mutate():
    rows = [{"n": 2, "total": 90}, {"n": 8, "total": 40}]
    assert suppress_rows(rows, "n", ["total"]) == [{"n": "<5", "total": None}, {"n": 8, "total": 40}]
    assert rows[0] == {"n": 2, "total": 90}


def test_checksums():
    assert valid_tw_ban(BAN) and not valid_tw_ban(BAD_BAN)
    assert valid_abn(ABN) and not valid_abn(ABN[:-1] + "7")
    assert valid_acn(ACN) and not valid_acn(ACN[:-1] + "8")


def test_scan_identifiers():
    assert kinds(f"id,{BAN}") == ["tw_ban"]
    assert kinds(f"統編{BAN}號") == ["tw_ban"]
    assert kinds(BAD_BAN) == ["tw_ban"]
    assert kinds(BAD_BAN, strict_ban=True) == []
    assert kinds(f"ABN {ABN}") == ["abn"]
    assert kinds(ABN.replace(" ", "")) == ["abn"]
    assert kinds(f"ACN {ACN}") == ["acn"]
    assert kinds(f"mail {EMAIL}.") == ["email"]
    assert kinds(BAN.translate(str.maketrans("0123456789", "０１２３４５６７８９"))) == ["tw_ban"]


@pytest.mark.parametrize("name", [
    "範例" + "股份有限" + "公司", "範例" + "有限" + "公司", "Example Pt" + "y Lt" + "d",
    "EXAMPLE PT" + "Y LT" + "D", "Example Co., " + "Ltd", "Example " + "Inc", "Example " + "Limited",
])
def test_scan_company_suffix(name):
    assert kinds(name) == ["company_suffix"]


def test_no_false_positives():
    clean = ("limited data; value 30173; share 0.576613; ratio 1.00000123; 2026-12-16; total 1234567; "
             "BUT NOT "
             + "LIMITED TO")
    assert kinds(clean) == []


def test_paths_and_cli(tmp_path, capsys):
    (tmp_path / "ok.csv").write_text("lga,n\nA,10\n", encoding="utf-8")
    assert main([str(tmp_path)]) == 0
    (tmp_path / "leak.csv").write_text(f"x\n{EMAIL}\n", encoding="utf-8")
    found = scan_paths([tmp_path])
    assert [(f.kind, f.line) for f in found] == [("email", 2)]
    assert main([str(tmp_path)]) == 1
    assert EMAIL not in capsys.readouterr().out
    with pytest.raises(FileNotFoundError):
        scan_paths([tmp_path / "missing"])
