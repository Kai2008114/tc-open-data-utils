import pytest

from au_lga_postcode import allocate, lgas, lookup


def test_reference_data():
    rows = lgas()
    assert len(rows) == 74
    assert len({name for name, _ in rows}) == 74
    assert sum(1 for _, code in rows if code) == 70


def test_shares_sum_to_one():
    from au_lga_postcode import _table
    for postcode, allocations in _table().items():
        assert sum(a.share for a in allocations) == pytest.approx(1, abs=1e-5), postcode


def test_lookup():
    assert lookup(5000)[0].lga_name == "CITY OF ADELAIDE"
    split = lookup(" 5008 ")
    assert len(split) == 2 and split[0].share > split[1].share
    assert lookup("3000") == [] and lookup(None) == [] and lookup("") == []


def test_allocate_complete():
    r = allocate({"5000": 10, "5008": 100})
    assert sum(r.by_lga.values()) == pytest.approx(110)
    assert r.unknown == 0 and not r.is_lower_bound


def test_allocate_unknown_is_flagged():
    r = allocate({"5000": 10, "9999": 3, None: 2})
    assert (r.unknown, r.total) == (5, 15)
    assert r.is_lower_bound and r.note.startswith("Lower bound: 5 of 15")
