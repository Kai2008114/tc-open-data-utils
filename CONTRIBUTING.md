# Contributing

Bugs and ideas: open a [GitHub issue](https://github.com/Kai2008114/tc-open-data-utils/issues).
Security problems: see [SECURITY.md](SECURITY.md). English or Chinese is fine.

## Changes

1. Fork, create a branch and open a pull request against `main`. Open an issue first for large changes.
2. Set up and run the same checks as CI:

```sh
pip install -e ".[dev]"
pytest
ruff check .
bandit -q -r src
pip-audit .
```

## Requirements

- **Tests:** new functionality and bug fixes must come with automated tests in `tests/`.
- **Warnings:** code must pass `ruff check` (rules in `pyproject.toml`) with no warnings. Follow PEP 8,
  with lines up to 110 characters.
- **Dependencies:** the package has none at run time; please keep it that way.
- **Python:** 3.9 or later.
- **Data:** no personal or business-identifying data in code, tests, issues or commits. Build identifier
  samples at run time from synthetic values, as `tests/test_public_deid_guard.py` does.
- **Data tables:** state the source and its licence, and update `DATA-LICENSE.md`.
- **Changelog:** add user-visible changes to `CHANGELOG.md`.

Contributions are accepted under the repository licences (MIT for code, CC BY 4.0 for data tables).
