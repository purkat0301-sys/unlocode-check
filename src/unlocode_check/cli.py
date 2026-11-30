"""Command line for unlocode-check."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

from . import __version__
from .codes import Result, check, compact


def _open(path: Path) -> io.StringIO:
    data = path.read_bytes()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return io.StringIO(data.decode("utf-16"))
    return io.StringIO(data.decode("utf-8-sig"))


def _col(headers: list[str], aliases: tuple[str, ...], explicit: str | None) -> str | None:
    lower = {h.lower().strip().replace(" ", "_"): h for h in headers}
    if explicit:
        return lower.get(explicit.lower().replace(" ", "_")) if explicit not in headers else explicit
    for a in aliases:
        if a in lower:
            return lower[a]
    return None


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="unlocode-check",
        description="Check UN/LOCODE format and country prefix on a shipment CSV or a single code.",
    )
    p.add_argument("--version", action="version", version=f"unlocode-check {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("code", help="check one code (USNYC or US NYC)")
    t.add_argument("value")
    t.add_argument("--format", choices=("text", "json"), default="text")
    s = sub.add_parser("csv", help="check a column of codes")
    s.add_argument("file")
    s.add_argument("--col", help="column name (default: locode, unlocode, port, place, origin, destination)")
    s.add_argument("--format", choices=("text", "json"), default="text")
    a = p.parse_args(argv)
    if a.cmd == "code":
        r = check(a.value)
        if a.format == "json":
            json.dump(r.__dict__, sys.stdout, indent=2)
            sys.stdout.write("\n")
        else:
            print(f"{compact(a.value) or a.value}: {'ok' if r.ok else r.reason}")
        return 0 if r.ok else 1
    path = Path(a.file)
    try:
        with _open(path) as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                raise ValueError(f"{path}: no header row")
            col = _col(
                list(reader.fieldnames),
                ("locode", "unlocode", "un_locode", "port", "place", "origin", "destination", "pol", "pod"),
                a.col,
            )
            if col is None:
                raise ValueError(f"{path}: no UN/LOCODE column (use --col)")
            rows: list[Result] = []
            locs: list[str] = []
            for n, rec in enumerate(reader, start=1):
                rows.append(check(rec.get(col) or ""))
                locs.append(f"row {n}")
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    bad = [r for r in rows if not r.ok]
    if a.format == "json":
        json.dump(
            {"rows": len(rows), "ok": len(rows) - len(bad), "errors": len(bad), "results": [r.__dict__ for r in rows]},
            sys.stdout,
            indent=2,
        )
        sys.stdout.write("\n")
    else:
        print(f"{len(rows)} code(s): {len(rows) - len(bad)} ok, {len(bad)} error(s)")
        for loc, r in zip(locs, rows):
            if not r.ok:
                print(f"{loc}: {r.raw}: {r.reason}")
    return 1 if bad else 0
