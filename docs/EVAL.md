# How unlocode-check was checked

There is no runtime copy of the UNECE directory in this repository, so the checks that can be tested automatically are format and country prefix.

- Unit tests accept spaced and compact forms (`US NYC`, `DEHAM`, `CNSHA`), reject short/long values and a non-letter country, and flag `XXNYC` as `unknown-country`. The country `KZ` is accepted as a prefix; that is not a claim that `KZZAK` is an assigned location.
- The made-up files in `examples/` are replayed in CI and must match `examples/*.out.txt`.
- 7 tests on Python 3.10-3.13.

The official directory remains the authority for assignment.
