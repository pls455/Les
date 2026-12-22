#!/usr/bin/env python3
"""Extract useful, non-code metadata inventories from a Unity IL2CPP metadata file."""
from __future__ import annotations
import argparse
import pathlib
import re
import struct

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("metadata", type=pathlib.Path)
    ap.add_argument("--output", type=pathlib.Path, default=pathlib.Path("output"))
    args = ap.parse_args()
    raw = args.metadata.read_bytes()
    args.output.mkdir(parents=True, exist_ok=True)
    if len(raw) < 8:
        raise SystemExit("Metadata file is too small")
    magic, version = struct.unpack_from("<II", raw, 0)
    (args.output / "METADATA_HEADER.txt").write_text(
        f"Magic: 0x{magic:08X}\nMetadata version: {version}\nFile size: {len(raw)} bytes\n",
        encoding="utf-8",
    )
    # Metadata strings may prefix source paths with a one-byte encoded path length.
    strings = re.findall(rb"[\\x20-\\x7e]{5,}", raw)
    decoded = [s.decode("utf-8", "ignore") for s in strings]
    paths = set()
    for item in decoded:
        match = re.search(r"(Assets\\\\.*?\\.cs)", item)
        if match:
            paths.add(match.group(1).replace("\\\\", "/"))
    ordered = sorted(paths)
    game = [p for p in ordered if not p.startswith(("Assets/Mirror/", "Assets/Yodo1/"))]
    (args.output / "UNITY_SOURCE_PATHS_FROM_METADATA.txt").write_text(
        "\\n".join(ordered) + ("\\n" if ordered else ""), encoding="utf-8"
    )
    (args.output / "GAME_SOURCE_PATHS_FROM_METADATA.txt").write_text(
        "\\n".join(game) + ("\\n" if game else ""), encoding="utf-8"
    )
    (args.output / "PATH_INVENTORY_SUMMARY.txt").write_text(
        f"Total unique source paths: {len(ordered)}\\n"
        f"Non-Mirror/non-Yodo1 paths: {len(game)}\\n"
        "These are source path strings retained in IL2CPP metadata; they are not source files.\\n",
        encoding="utf-8",
    )
    print(f"Extracted {len(ordered)} paths ({len(game)} project/game paths).")

if __name__ == "__main__":
    main()
