#!/usr/bin/env python3
"""Verify release integrity; this does not build or test the application."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

SHA_LINE = re.compile(r"([0-9a-fA-F]{64})[ \t]+\*?([^/\\\s][^/\\]*)")

def read_manifest(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = SHA_LINE.fullmatch(line)
        if not match:
            raise ValueError(f"{path.name}:{number}: invalid checksum entry")
        digest, name = match.groups()
        if name != name.strip() or name in (".", "..") or ":" in name or name in entries:
            raise ValueError(f"{path.name}:{number}: invalid or duplicate filename")
        entries[name] = digest.lower()
    if not entries:
        raise ValueError("empty checksum manifest")
    return entries

def verify_files(entries: dict[str, str], directory: Path) -> list[str]:
    verified = []
    for name, expected in entries.items():
        path = directory / name
        if not path.is_file() or path.is_symlink():
            raise ValueError(f"{name}: missing regular file")
        with path.open("rb") as stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected:
            raise ValueError(f"{name}: checksum mismatch")
        verified.append(name)
    return verified

def verify_metadata(entries: dict[str, str], metadata: dict) -> list[str]:
    if not isinstance(metadata, dict) or not isinstance(metadata.get("assets"), list):
        raise ValueError("invalid GitHub release JSON")
    assets = {}
    for asset in metadata["assets"]:
        if not isinstance(asset, dict) or not isinstance(asset.get("name"), str):
            raise ValueError("invalid asset metadata")
        name = asset["name"]
        if name in assets:
            raise ValueError(f"{name}: duplicate release asset")
        assets[name] = asset
    verified = []
    for name, expected in entries.items():
        asset = assets.get(name)
        if not asset:
            raise ValueError(f"{name}: missing release asset")
        if asset.get("state") != "uploaded" or not isinstance(asset.get("size"), int) or asset["size"] <= 0:
            raise ValueError(f"{name}: asset is not an uploaded, nonempty file")
        if asset.get("digest") != f"sha256:{expected}":
            raise ValueError(f"{name}: release digest missing or different")
        verified.append(name)
    return verified

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).resolve().parents[1] / "SHA256SUMS.txt")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--directory", type=Path, help="directory containing downloaded release ZIP files")
    mode.add_argument("--release-json", type=Path, help="GitHub REST API release JSON; checks reported digests, not bytes")
    args = parser.parse_args()
    try:
        entries = read_manifest(args.manifest)
        if args.directory is not None:
            checked = verify_files(entries, args.directory)
            description = "local file SHA-256"
        else:
            checked = verify_metadata(entries, json.loads(args.release_json.read_text(encoding="utf-8")))
            description = "GitHub-reported SHA-256 (metadata only)"
        for name in checked:
            print(f"OK ({description}): {name}")
        print(f"Verified {len(checked)} expected assets; no application/runtime tests performed.")
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
