#!/usr/bin/env python3
"""Keep source downloads and checksum-verified original captures in ignored storage."""

import argparse
import hashlib
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from replay import CACHE, ROOT

MAX_BYTES = 25 * 1024 * 1024


def materialize(source):
    """A completed destination contains the entire original evidence set or nothing."""
    expected = json.loads((ROOT / "evidence" / "original-sha256.json").read_text())
    if CACHE.exists() or CACHE.is_symlink():
        raise ValueError("data/evidence already exists; use a clean checkout or move the existing cache aside")
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=CACHE.parent, prefix="materialize-") as temporary:
        staged = Path(temporary) / "evidence"
        for relative, digest in expected.items():
            content = (source / relative).read_bytes()
            if hashlib.sha256(content).hexdigest() != digest:
                raise ValueError(f"Original checksum mismatch for {relative}")
            destination = staged / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(content)
        staged.rename(CACHE)
    print(f"Materialized {len(expected)} files under data/evidence")


def fetch(url, name, expected):
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username is not None:
        raise ValueError("Use a public HTTPS source URL without credentials")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name):
        raise ValueError("Use a simple output filename")
    if expected and not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise ValueError("Expected a lowercase SHA-256 digest")
    with urlopen(Request(url, headers={"User-Agent": "corporate-action-audit/1.0"}), timeout=15) as response:
        content = response.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise ValueError("Source exceeded the 25 MiB download limit")
    actual = hashlib.sha256(content).hexdigest()
    if expected and actual != expected:
        raise ValueError("Downloaded bytes differ from the requested original SHA-256")
    output = ROOT / "data" / "fetched" / name
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(content)
    print(f"{actual}  {output.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    local = commands.add_parser("materialize", help="import an authorized local original evidence directory")
    local.add_argument("source", type=Path)
    remote = commands.add_parser("fetch", help="retrieve one permitted source directly, per docs/SOURCES.md")
    remote.add_argument("url")
    remote.add_argument("name")
    remote.add_argument("--sha256")
    args = parser.parse_args()
    try:
        if args.command == "materialize":
            materialize(args.source)
        else:
            fetch(args.url, args.name, args.sha256)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
