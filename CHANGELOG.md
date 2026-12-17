# Changelog

Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `SECURITY.md`, `CONTRIBUTING.md`, this changelog, an OpenSSF checklist and a CI workflow.
- `dev` extra with the test and static analysis tools.

### Changed
- Building now needs setuptools 77 or later (SPDX licence string).
- Warnings are errors in the test run.

## [0.1.0] - 2026-12-16

Initial release.

- `tw_area_norm`: Taiwan county/city and township/district name normalisation.
- `au_lga_postcode`: South Australia postcode to council area population weights.
- `public_deid_guard`: small-cell suppression and identifier scanning, with a command line.

No publicly known vulnerabilities (CVE or similar) are fixed in this release.
