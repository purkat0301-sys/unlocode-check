> **Need to check a column of UN/LOCODEs on a shipment file? Start here.**
> unlocode-check confirms that a code is five characters (two-letter country + three-character location), with or without a space (`USNYC` or `US NYC`), and that the country prefix is in ISO 3166-1. It does not look the location up in the UNECE directory.

<div align="center">

# unlocode-check

**Is this UN/LOCODE well formed, and is the country prefix real?**

[![CI](https://github.com/purkat0301-sys/unlocode-check/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/unlocode-check/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/csv.svg" alt="unlocode-check csv reporting an unknown country prefix and a code that is too short" width="800">

<sub>Real output on the fictional file in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

A typo such as `USNY` or a made-up prefix `XXNYC` will pass a visual glance of a spreadsheet. unlocode-check is a local format check you can run in CI. A passing code is **not** proof that UNECE has assigned that location.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/unlocode-check

unlocode-check code "US NYC"
unlocode-check csv shipments.csv
```

The CSV command looks for columns named `locode`, `unlocode`, `port`, `origin`, `destination`, `pol` or `pod`. Override with `--col`.

## What it checks

| Reason | Meaning |
|---|---|
| `bad-length` | Not exactly five characters after spaces and hyphens are removed |
| `bad-format` | The first two characters are not letters, or the last three are not letters or digits |
| `unknown-country` | The first two letters are not an ISO 3166-1 alpha-2 code (snapshot dated 2026-12-01), nor the withdrawn code `AN` or user-assigned `XK`, which appear in UN/LOCODE files |

Exit codes: `0` all ok, `1` one or more bad codes, `2` usage or read error.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/unlocode-check
- run: unlocode-check csv shipments.csv
```

## Limitations

- The official [UNECE UN/LOCODE directory](https://unece.org/trade/cefact/unlocode-code-list-country-and-territory) is the authority for whether a location exists, is a port, or has been retired. This tool does not ship that directory and does not fetch it.
- The country list is a dated snapshot, not a live ISO feed.
- IATA airport codes without a country prefix (`JFK`) are not UN/LOCODEs and are rejected on length.
- Tested on made-up tables, not on a live shipment book.

## Compared with other options

A GitHub search on 2026-12-01 found no dedicated UN/LOCODE CSV linter under this name. ERP and booking systems validate against their own copies of the directory; unlocode-check is a local format check.

Related: [incoterm-check](https://github.com/purkat0301-sys/incoterm-check), [landed-cost](https://github.com/purkat0301-sys/landed-cost).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
