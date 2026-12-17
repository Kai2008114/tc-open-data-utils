# OpenSSF Best Practices: Passing level worksheet

Draft answers for the form at https://www.bestpractices.dev/ (criteria list: https://www.bestpractices.dev/en/criteria/0).
This is a self-assessment; no badge has been awarded. Answers that link to `main` are true only once these files are merged there.

**67 criteria:** 50 Met, 13 N/A, 3 for the maintainer to confirm, 1 Unmet (SUGGESTED, does not block Passing).

## Local results (2026-12-17, Windows, Python 3.14.4)

| Check | Result |
|---|---|
| `python -X dev -W error -m pytest --cov=src --cov-branch` | 45 passed, 96% coverage |
| `ruff check .` | no findings |
| `bandit -q -r src` | no findings |
| `pip-audit .` | no known vulnerabilities (the package has no runtime dependencies) |
| `python -m public_deid_guard src tests` | 0 findings |
| `python -m build` | sdist and wheel built |

Not verified: Python 3.9 and Linux (covered by the CI matrix), and the CI workflow itself, which has not run on GitHub yet.

## Manual steps

1. Review, push the branch, open a pull request, check that CI is green, merge.
2. Enable private vulnerability reporting: repository Settings, Advanced Security.
3. Tag the initial release: `git tag -a v0.1.0 a25cff0 -m v0.1.0`, then push the tag.
4. Sign in to https://www.bestpractices.dev/ with GitHub, add `https://github.com/Kai2008114/tc-open-data-utils`, fill in the answers below.
5. Answer the CONFIRM items yourself.
6. After the badge is awarded, add it to README.md.

## Basics

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `description_good` | MUST | Met | README states what the three modules do. |
| `interact` | MUST | Met | README 'Feedback and contributing': source, issues, CONTRIBUTING.md. |
| `contribution` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/CONTRIBUTING.md (fork, branch, pull request). |
| `contribution_requirements` | SHOULD | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/CONTRIBUTING.md#requirements |
| `floss_license` | MUST | Met | Code MIT; data tables CC BY 4.0. |
| `floss_license_osi` | SUGGESTED | Met | MIT is OSI approved. |
| `license_location` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/LICENSE and https://github.com/Kai2008114/tc-open-data-utils/blob/main/DATA-LICENSE.md |
| `documentation_basics` | MUST | Met | README: install, usage, limits. |
| `documentation_interface` | MUST | Met | README documents inputs, outputs and the command line with exit status; docstrings in src/. |
| `sites_https` | MUST | Met | Repository and downloads are on github.com over HTTPS. |
| `discussion` | MUST | Met | GitHub issues: searchable, addressable by URL, open to new users. |
| `english` | SHOULD | Met | Documentation and code comments are in English; reports in English are accepted. |
| `maintained` | MUST | CONFIRM | Confirm you intend to keep maintaining the project. |

## Change Control

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `repo_public` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils |
| `repo_track` | MUST | Met | git records change, author and date. |
| `repo_interim` | MUST | Met | Development is in git on a public repository; changes after 0.1.0 are visible before the next release. |
| `repo_distributed` | SUGGESTED | Met | git. |
| `version_unique` | MUST | Met | 0.1.0 in pyproject.toml. |
| `version_semver` | SUGGESTED | Met | Semantic Versioning, stated in CHANGELOG.md. |
| `version_tags` | SUGGESTED | Unmet | No git tag yet. Tag v0.1.0 on the initial release commit, then answer Met. |
| `release_notes` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/CHANGELOG.md |
| `release_notes_vulns` | MUST | N/A | No publicly known vulnerabilities with a CVE or similar have existed. |

## Reporting

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `report_process` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/issues (linked from README and CONTRIBUTING.md). |
| `report_tracker` | SHOULD | Met | GitHub issues. |
| `report_responses` | MUST | Met | New project: no bug reports received yet, so none are unanswered. |
| `enhancement_responses` | SHOULD | Met | New project: no enhancement requests received yet. |
| `report_archive` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/issues |
| `vulnerability_report_process` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/SECURITY.md |
| `vulnerability_report_private` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/SECURITY.md (private email; GitHub private reporting if enabled). |
| `vulnerability_report_response` | MUST | N/A | No vulnerability reports received in the last 6 months. Future reports need a first response within 14 days. |

## Quality

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `build` | MUST | Met | `python -m build` produces sdist and wheel (checked locally). |
| `build_common_tools` | SUGGESTED | Met | setuptools via pyproject.toml, pip. |
| `build_floss_tools` | SHOULD | Met | CPython, setuptools, pip. |
| `test` | MUST | Met | pytest suite in tests/; how to run it is in README and CONTRIBUTING.md. |
| `test_invocation` | SHOULD | Met | `pytest` |
| `test_most` | SUGGESTED | Met | 45 tests, 96% coverage (statements and branches) measured locally. |
| `test_continuous_integration` | SUGGESTED | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/.github/workflows/ci.yml on every pull request and push to main. |
| `test_policy` | MUST | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/CONTRIBUTING.md: new functionality and fixes must come with tests. |
| `tests_are_added` | MUST | Met | The only feature release (0.1.0) shipped all three modules together with their tests. |
| `tests_documented_added` | SUGGESTED | Met | https://github.com/Kai2008114/tc-open-data-utils/blob/main/CONTRIBUTING.md#requirements |
| `warnings` | MUST | Met | ruff with E, F, W, B and S rules; pytest treats warnings as errors. |
| `warnings_fixed` | MUST | Met | ruff reports no findings; test run has no warnings. |
| `warnings_strict` | SUGGESTED | Met | Warnings fail CI. Only exceptions: assert in tests (S101) and line length in one data table. |

## Security

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `know_secure_design` | MUST | CONFIRM | Personal attestation by a primary developer (saltzer-schroeder design principles). |
| `know_common_errors` | MUST | CONFIRM | Personal attestation by a primary developer. Relevant here: ReDoS in scanner regexes, CSV/path input handling, false negatives that leak identifiers. |
| `crypto_published` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_call` | SHOULD | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_floss` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_keylength` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_working` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_weaknesses` | SHOULD | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_pfs` | SHOULD | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_password_storage` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `crypto_random` | MUST | N/A | The software uses no cryptography, network protocols or passwords. Identifier checksums are data validation, not security mechanisms. |
| `delivery_mitm` | MUST | Met | Delivered from GitHub over HTTPS or SSH. |
| `delivery_unsigned` | MUST | Met | No hashes are fetched over http. |
| `vulnerabilities_fixed_60_days` | MUST | Met | No known vulnerabilities; no runtime dependencies. |
| `vulnerabilities_critical_fixed` | SHOULD | Met | None reported. |
| `no_leaked_credentials` | MUST | Met | The code needs no credentials; GitHub secret scanning and push protection are enabled; keyword search of git history found nothing. |

## Analysis

| Criterion | Level | Answer | Justification |
|---|---|---|---|
| `static_analysis` | MUST | Met | ruff and bandit (CI); pip-audit for declared dependencies. |
| `static_analysis_common_vulnerabilities` | SUGGESTED | Met | bandit and ruff's S rules. |
| `static_analysis_fixed` | MUST | Met | bandit reports no findings. |
| `static_analysis_often` | SUGGESTED | Met | Every pull request and push to main, plus weekly. |
| `dynamic_analysis` | SUGGESTED | Met | Test suite with 96% coverage, run with `python -X dev -W error`. |
| `dynamic_analysis_unsafe` | SUGGESTED | N/A | Pure Python, a memory-safe language. |
| `dynamic_analysis_enable_assertions` | SUGGESTED | Met | Tests run with assertions enabled (no -O) and Python development mode. |
| `dynamic_analysis_fixed` | MUST | N/A | Dynamic analysis has found no exploitable vulnerabilities. |
