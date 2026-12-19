"""Synthetic regression tests for IPS size-changing patches.

Run from the repository root:
    python research/scripts/check_ips_sizes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path("outputs/treasure_hunter_fr").resolve()))
from thg_project import make_ips, apply_ips


def check(source, target, label):
    patch = make_ips(source, target)
    actual = apply_ips(source, patch)
    assert actual == target, label
    print("PASS", label)


check(b"ABCDEF", b"ABxDEF", "same-size patch")
check(bytes(range(256)) * 4, bytes(range(255, -1, -1)) * 4,
      "large same-size patch split into legal records")
check(b"JP-ROM" * 100, b"FR-ROM" * 200,
      "patch expands a source image")
check(b"FR-ROM" * 200, b"JP-ROM" * 100,
      "patch truncates a source image")
check(b"\x00" * 32, b"\x00" * 32 + b"\x00" * 128,
      "expansion explicitly writes a zero-filled tail")
check(b"\x11" * 64, b"\x11" * 64 + b"\x00\x22" * 64,
      "expansion writes mixed zero and nonzero tail bytes")

# The IPS EOF marker is followed by a three-byte truncation size only when
# the target is shorter. Expansion relies on actual writes in the new tail.
expanded = make_ips(b"A", b"A" + b"\x00" * 16)
assert expanded[-3:] == b"EOF"
shrunk = make_ips(b"A" * 32, b"A")
assert shrunk[-6:-3] == b"EOF" and int.from_bytes(shrunk[-3:], "big") == 1
print("PASS IPS EOF/truncation conventions")
