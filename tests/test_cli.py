import json
from pathlib import Path
from unlocode_check.cli import main

EX = Path(__file__).resolve().parents[1] / "examples"


def test_code_ok(capsys):
    assert main(["code", "US NYC"]) == 0
    assert "ok" in capsys.readouterr().out


def test_code_bad():
    assert main(["code", "XXNYC"]) == 1


def test_csv_clean():
    assert main(["csv", str(EX / "ports-clean.csv")]) == 0


def test_csv_messy(capsys):
    assert main(["csv", str(EX / "ports.csv"), "--format", "json"]) == 1
    data = json.loads(capsys.readouterr().out)
    reasons = {r["reason"] for r in data["results"] if not r["ok"]}
    assert "unknown-country" in reasons
    assert "bad-length" in reasons


def test_missing():
    assert main(["csv", "/no/ports.csv"]) == 2
