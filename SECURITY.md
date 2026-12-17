# Security policy

## Supported versions

Fixes are made on the latest release and `main`.

## Reporting a vulnerability

Please do not open a public issue.

- Email research@taiwancapex.com with the subject `SECURITY: tc-open-data-utils`.
- If the repository's Security tab offers "Report a vulnerability", you can use that instead.

Include the affected version or commit, steps to reproduce with **synthetic data only** (never send
real personal or business identifiers), and the impact you expect.

For `public_deid_guard`, an identifier format that should be detected but is not counts as a report we
want. The limits already listed in the README are known and can go in a normal issue.

## What happens next

1. We acknowledge the report.
2. We reproduce it and assess severity, and tell you the outcome.
3. We fix confirmed issues privately where needed, then release a new version.
4. The fix is noted in `CHANGELOG.md`, with any CVE or advisory identifier. You are credited if you wish.
