#!/usr/bin/env python3
"""Generate a new sfdisk layout from a verified snapshot of this ThinkPad."""
import json
import re
import sys
from pathlib import Path

ROOT = "/dev/nvme0n1"
ESP = "c12a7328-f81f-11d2-ba4b-00a0c93ec93b"
LINUX = "0fc63daf-8483-4772-8e79-3d69d8477de4"
BASIC = "ebd0a0a2-b9e5-4433-87c0-68b6b72699c7"
TARGET_BYTES = 120_000_000_000


def layout(table, dump):
    if (table["label"], table["device"], table["unit"], table["sectorsize"]) != (
        "gpt", ROOT, "sectors", 512
    ):
        raise ValueError("Unexpected disk or sector geometry")
    parts = table["partitions"]
    if len(parts) != 2:
        raise ValueError("Expected only EFI and Mint")
    esp, mint = parts
    if (esp["node"], esp["type"].lower(), esp["start"], esp["size"]) != (
        ROOT + "p1", ESP, 2048, 1048576
    ) or (mint["node"], mint["type"].lower(), mint["start"], mint["size"]) != (
        ROOT + "p2", LINUX, 1050624, 999163904
    ):
        raise ValueError("Disk layout differs from the inventory")
    count = TARGET_BYTES // 512
    end = min(mint["start"] + mint["size"], table["lastlba"] + 1)
    start = (end - count) // 2048 * 2048
    size = start - mint["start"]
    if size <= 0 or size % 8 or start + count > end:
        raise ValueError("Invalid new partition limits")
    lines = dump.splitlines()
    indexes = [i for i, v in enumerate(lines) if v.startswith(mint["node"] + " ")]
    if len(indexes) != 1:
        raise ValueError("Mint missing from the original table")
    i = indexes[0]
    lines[i], changed = re.subn(r"\bsize=\s*\d+", f"size={size}", lines[i])
    if changed != 1:
        raise ValueError("Unexpected sfdisk partition record")
    lines.append(f'{ROOT}p3 : start={start}, size={count}, type={BASIC}, name="Tahoe120"')
    return "\n".join(lines) + "\n", size


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    table = json.loads((folder / "old.json").read_text())["partitiontable"]
    new, size = layout(table, (folder / "old.sfdisk").read_text())
    (folder / "new.sfdisk").write_text(new)
    (folder / "mint-sectors").write_text(f"{size}\n")
