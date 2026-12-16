"""Command line: exit status 1 when any finding is reported, so it can gate a release."""
import argparse
import sys

from . import scan_paths


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="public_deid_guard", description="Scan files for identifiers.")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--strict-ban", action="store_true", help="only checksum-valid 8-digit numbers")
    args = ap.parse_args(argv)
    found = scan_paths(args.paths, strict_ban=args.strict_ban)
    for f in found:
        print(f"{f.source}:{f.line}: {f.kind}: {f.masked}")
    print(f"{len(found)} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
