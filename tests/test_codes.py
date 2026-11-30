from unlocode_check.codes import check, compact


def test_spaced_and_compact():
    assert check("US NYC").ok and check("USNYC").compact == "USNYC"
    assert compact("de ham") == "DEHAM"
    assert check("DEHAM").ok
    assert check("CNSHA").ok  # Shanghai
    assert check("KZZAK").ok  # country prefix KZ is valid; assignment is not checked


def test_bad():
    assert check("").reason == "empty"
    assert check("USNY").reason == "bad-length"
    assert check("USNYCX").reason == "bad-length"
    assert check("12NYC").reason == "bad-format"
    assert check("XXNYC").reason == "unknown-country"
