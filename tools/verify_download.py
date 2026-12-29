"""Check one Agent Hub download against the SHA256SUMS.txt beside it."""

import argparse
import hashlib
from pathlib import Path
import re
import sys


def expected_digest(manifest, filename):
    # Read names as labels only. Never open paths supplied by the manifest.
    entries = {}
    with manifest.open(encoding="utf-8-sig") as lines:
        for number, line in enumerate(lines, start=1):
            if not line.strip():
                continue
            match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *]([A-Za-z0-9][A-Za-z0-9_.-]*)", line.rstrip("\n"))
            if not match:
                raise ValueError(f"Invalid SHA256SUMS.txt entry on line {number}.")
            digest, name = match.groups()
            if name in entries:
                raise ValueError(f"Duplicate SHA256SUMS.txt entry on line {number}.")
            entries[name] = digest.lower()
    if filename not in entries:
        raise ValueError("No entry in SHA256SUMS.txt matches the exact download name.")
    return entries[filename]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("download", type=Path, help="path to the file, with its original name")
    download = parser.parse_args().download
    manifest = download.parent / "SHA256SUMS.txt"
    try:
        if not download.is_file() or not manifest.is_file():
            raise ValueError("Place the download and SHA256SUMS.txt in the same folder.")
        expected = expected_digest(manifest, download.name)
        digest = hashlib.sha256()
        with download.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
    except (OSError, UnicodeError):
        print("Cannot read the download or SHA256SUMS.txt.", file=sys.stderr)
        return 2
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    if digest.hexdigest() != expected:
        print("Mismatch. Do not open this file. Check the release and download again.", file=sys.stderr)
        return 1

    print(f"Match: {download.name} agrees with SHA256SUMS.txt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
