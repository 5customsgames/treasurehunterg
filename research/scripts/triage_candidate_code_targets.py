#!/usr/bin/env python3
"""Verify the D1EDD8E false 0F-root caused by a 65816 indirect-jump table.

Usage:
  python triage_candidate_code_targets.py english_rom.zip
"""
import argparse
import hashlib
from pathlib import Path
import zipfile

EXPECTED = "aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b"


def read_rom(path):
    path = Path(path)
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            names = [n for n in archive.namelist() if n.lower().endswith((".sfc", ".smc"))]
            if len(names) != 1:
                raise ValueError("Le ZIP doit contenir exactement une ROM.")
            raw = archive.read(names[0])
    else:
        raw = path.read_bytes()
    if len(raw) % 0x8000 == 512:
        raw = raw[512:]
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED:
        raise ValueError(f"ROM anglaise inattendue : {digest}")
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom")
    args = parser.parse_args()
    rom = read_rom(args.rom)

    # At PC 91:DC43 the routine ends in JMP ($DC49,X).
    code = bytes.fromhex("8b4babda ad0619 0aaa 7c49dc".replace(" ", ""))
    if rom[0x08DC43:0x08DC43 + len(code)] != code:
        raise ValueError("Signature du dispatcher 91:DC43 différente.")

    table = bytes.fromhex("59dca3dca8dcaddcb2dcfadc44dd8edd")
    if rom[0x08DC49:0x08DC49 + len(table)] != table:
        raise ValueError("Table indirecte à 91:DC49 différente.")
    targets = [int.from_bytes(table[i:i + 2], "little") for i in range(0, len(table), 2)]
    if targets[-1] != 0xDD8E:
        raise ValueError("L'entrée attendue DD8E n'est pas présente.")

    # The 0F/F7FC/FF sequence is at 1E:DD8E, but that is not the jump target.
    # In the dispatcher's bank 91, DD8E resolves to file PC 08:DD8E.
    target_code = bytes.fromhex("faaba9019d1517")
    if rom[0x08DD8E:0x08DD8E + len(target_code)] != target_code:
        raise ValueError("Le code cible 91:DD8E ne correspond plus.")
    false_root = bytes.fromhex("0ff7fcff")
    if rom[0x1EDD8D:0x1EDD8D + len(false_root)] != false_root:
        raise ValueError("La signature du faux candidat D1EDD8E a changé.")

    print("ROM SHA-256: PASS")
    print("Dispatcher 91:DC43 (JMP ($DC49,X)): PASS")
    print("Entrée de table DD8E: PASS")
    print("Cible 91:DD8E = code 65816 (FA AB A9 01 9D 15 17): PASS")
    print("Séquence 1EDD8D = 0F F7 FC FF: PASS")
    print("VERDICT: D1EDD8E est un faux positif du scan 0F, pas une racine de dialogue.")


if __name__ == "__main__":
    main()
