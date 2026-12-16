import pytest

from tw_area_norm import AREAS, Area, clean, normalize_county, parse


def test_counts():
    towns = [c + t for c, ts in AREAS.items() for t in ts]
    assert len(AREAS) == 22
    assert len(towns) == len(set(towns)) == 368


def test_every_current_name_round_trips():
    for county, towns in AREAS.items():
        for town in towns:
            assert parse(county + town) == Area(county, town)


def test_clean():
    assert clean(" 台中市 東　區 ") == "臺中市東區"


@pytest.mark.parametrize("raw, expected", [
    ("台北縣板橋市", "新北市板橋區"),
    ("新北市土城市中央路", "新北市土城區"),
    ("桃園縣中壢市", "桃園市中壢區"),
    ("桃園市桃園市", "桃園市桃園區"),
    ("台南縣新市鄉", "臺南市新市區"),
    ("台南市中區", "臺南市中西區"),
    ("臺中市中區", "臺中市中區"),
    ("高雄縣三民鄉", "高雄市那瑪夏區"),
    ("高雄市三民區", "高雄市三民區"),
    ("高雄市前鎮區", "高雄市前鎮區"),
    ("臺南市左鎮區", "臺南市左鎮區"),
    ("彰化縣員林鎮", "彰化縣員林市"),
    ("苗栗縣頭份鎮", "苗栗縣頭份市"),
    ("１１０ 台北市信義區", "臺北市信義區"),
    ("臺灣省雲林縣台西鄉", "雲林縣臺西鄉"),
    ("板橋區", "新北市板橋區"),
])
def test_parse(raw, expected):
    assert parse(raw).full == expected


def test_unresolved():
    assert parse("中正區") is None          # in more than one city
    assert parse("") is None
    assert parse("火星") is None
    assert parse("臺北市某某路") == Area("臺北市", None)
    assert normalize_county("台北縣") == "新北市"
    assert normalize_county("臺北") is None
