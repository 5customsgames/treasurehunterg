#!/usr/bin/env python3
"""Build the Alpha 41 follow-up from the exact Alpha 40 French ROM.

The ROMs and IPS files are generated in work/ and must not be committed.
"""
import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2] / "outputs" / "treasure_hunter_fr"
sys.path.insert(0, str(PROJECT_DIR))

from thg_codec import (Decoder, load_rom, SOURCE_SHA256, JP_SHA256,
                       french_font, japanese_view, FR_CODES)
from thg_project import (Allocator, apply_ips, jump, make_ips, token_chunks,
                         validate_translation)
import thg_inventory_commands

NEW_IDS = [
    "D029BA2", "D05E425", "D0A2D30", "D0ABFC7", "D0B5577",
    "D0B9CD5", "D15C4C3", "D194C31", "D1AF951", "D1AF9AC",
    "D0F259D", "D0F38F9", "D0F62B0", "D0F92D1", "D1F7926",
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def merge_ranges(ranges):
    merged = []
    for start, end in sorted((int(a), int(b)) for a, b in ranges if b > a):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--us", required=True)
    ap.add_argument("--jp", required=True)
    ap.add_argument("--alpha40", required=True)
    ap.add_argument("--alpha40-build", required=True)
    ap.add_argument("--project", default=str(PROJECT_DIR / "projet_fr.json"))
    ap.add_argument("--out-rom", required=True)
    ap.add_argument("--us-ips", required=True)
    ap.add_argument("--jp-ips", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()

    _, us = load_rom(args.us)
    _, jp = load_rom(args.jp, True)
    base_fr = Path(args.alpha40).read_bytes()
    build40 = json.loads(Path(args.alpha40_build).read_text(encoding="utf-8"))
    project = json.loads(Path(args.project).read_text(encoding="utf-8"))
    roots = json.loads((PROJECT_DIR / "dialog_source_roots.json").read_text(encoding="utf-8"))
    kanji = json.loads((PROJECT_DIR / "jp_characters.json").read_text(encoding="utf-8"))["characters"]

    if sha(us) != SOURCE_SHA256 or sha(jp) != JP_SHA256:
        raise ValueError("ROM source US/JP incompatible.")
    expected_alpha40 = build40.get("target_sha256", build40.get("sha256"))
    if len(base_fr) != 4 * 1024 * 1024 or sha(base_fr) != expected_alpha40:
        raise ValueError("La ROM alpha40 ne correspond pas à son rapport de build.")
    if project.get("source_sha256") != SOURCE_SHA256:
        raise ValueError("Catalogue français incompatible avec la ROM US.")

    by_id = {row["id"]: row for row in project["entries"]}
    if not set(NEW_IDS) <= set(by_id):
        raise ValueError("Le catalogue ne contient pas les 15 nouvelles répliques.")
    selected = sorted((by_id[key] for key in NEW_IDS), key=lambda row: row["offset"])
    if not {row["offset"] for row in selected} <= set(roots["offsets"]):
        raise ValueError("Le manifeste ne contient pas les 15 racines.")
    short_roots = set(roots.get("reviewed_short_offsets", []))
    if any(sum(ch.isalpha() for ch in row["english"]) < 6 and row["offset"] not in short_roots
           for row in selected):
        raise ValueError("Une racine courte manque dans reviewed_short_offsets.")

    decoder = Decoder(us)
    font = french_font(us)
    checked = []
    selected_ids = set(NEW_IDS)
    for row in selected:
        off = row["offset"]
        src = decoder.decode(off)
        jp_text, jp_len = japanese_view(jp, off, kanji)
        if us[off - 1] != 0x0F or jp[off - 1] != 0x0F:
            raise ValueError(f"{row['id']} : marqueur 0F absent.")
        if src["terminator"] != 0xFE:
            raise ValueError(f"{row['id']} : terminateur source différent de FE.")
        expected = {
            "length": src["length"],
            "raw_hex": us[off:off + src["length"]].hex(),
            "english": src["text"],
            "references": src["refs"],
            "controls": src["controls"],
            "japanese": jp_text,
            "jp_raw_hex": jp[off:off + jp_len].hex(),
        }
        for field, value in expected.items():
            if row.get(field) != value:
                raise ValueError(f"{row['id']} : métadonnée {field} différente de la source.")
        raw, widths = validate_translation(row, us, font)
        end = off + row["length"] - 1
        if base_fr[off - 1] != 0x0F or base_fr[off:end + 1] != us[off:end + 1]:
            raise ValueError(f"{row['id']} : racine non intacte dans alpha40.")
        for other in project["entries"]:
            if other["id"] not in selected_ids and off < other["offset"] + other["length"] and other["offset"] < end + 1:
                raise ValueError(f"{row['id']} chevauche {other['id']}.")
        checked.append((row, raw, widths, end))

    for (a, _, _, end_a), (b, _, _, _) in zip(checked, checked[1:]):
        if a["offset"] + a["length"] > b["offset"]:
            raise ValueError(f"Racines imbriquées : {a['id']} / {b['id']}.")

    reserved = [(a, a + n) for a, n in build40["allowed_write_spans"]]
    reserved += [(a, a + n) for a, n in build40["allocations"]]
    reserved += [(a, a + 0x8000) for a in build40["native_table_banks"]]
    if build40.get("inventory_commands_translated") or build40.get("battle_announcement_details"):
        reserved.append((thg_inventory_commands.FONT_BANK, thg_inventory_commands.FONT_BANK + 0x8000))
    reserved += [(r["offset"], r["offset"] + r["length"]) for r in project["entries"]]
    allocator = Allocator(base_fr, merge_ranges(reserved))
    result = bytearray(base_fr)
    changes = []

    for row, raw, widths, end in checked:
        chunks = token_chunks(raw)
        positions = [allocator.allocate(len(chunk) + 5) for chunk in chunks]
        for i, (chunk, pos) in enumerate(zip(chunks, positions)):
            target = positions[i + 1] if i + 1 < len(positions) else end
            result[pos:pos + len(chunk) + 5] = chunk + jump(target)
        root = row["offset"]
        result[root:end] = jump(positions[0]) + b"\x11" * (end - root - 5)
        changes.append({
            "id": row["id"], "offset": root, "french": row["french"],
            "source_length": row["length"], "encoded_length": len(raw),
            "widths": widths, "segments": positions,
            "jump_targets": positions[1:] + [end], "terminator": "FE",
        })

    result[0x7FDC:0x7FE0] = b"\xff\xff\x00\x00"
    checksum = sum(result) & 0xFFFF
    struct.pack_into("<HH", result, 0x7FDC, checksum ^ 0xFFFF, checksum)
    result = bytes(result)

    us_ips, jp_ips = make_ips(us, result), make_ips(jp, result)
    if apply_ips(us, us_ips) != result or apply_ips(jp, jp_ips) != result:
        raise ValueError("Les IPS US/JP ne reconstruisent pas la même ROM française.")

    reverse_codes = {value: key for key, value in FR_CODES.items()}
    fr_decoder = Decoder(result)
    for change, (row, raw, _, end) in zip(changes, checked):
        for i, pos in enumerate(change["segments"]):
            if len(change["segments"]) != 1:
                raise ValueError(f"{row['id']} : découpage multi-segment à vérifier manuellement.")
            decoded = fr_decoder.decode(0, raw=raw + b"\xfe")
            decoded_text = re.sub(
                r"<BYTE:([0-9A-F]{2})>",
                lambda m: reverse_codes.get(int(m.group(1), 16), m.group(0)),
                decoded["text"],
            )
            if decoded_text != row["french"].replace("’", "'"):
                raise ValueError(f"{row['id']} : redécodage français différent.")
            if result[pos + len(raw):pos + len(raw) + 5] != jump(change["jump_targets"][i]):
                raise ValueError(f"{row['id']} : saut de segment invalide.")
        if result[row["offset"]:row["offset"] + 5] != jump(change["segments"][0]) or result[end] != 0xFE:
            raise ValueError(f"{row['id']} : saut racine ou terminateur FE invalide.")

    for path in (args.out_rom, args.us_ips, args.jp_ips, args.report):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_rom).write_bytes(result)
    Path(args.us_ips).write_bytes(us_ips)
    Path(args.jp_ips).write_bytes(jp_ips)
    report = {
        "version": "alpha41-unindexed-dialogues",
        "base_alpha40_sha256": sha(base_fr),
        "source_us_sha256": sha(us), "source_jp_sha256": sha(jp),
        "target_sha256": sha(result), "target_size": len(result),
        "checksum": f"{checksum:04X}",
        "dialogues_added": len(changes), "ids": NEW_IDS, "changes": changes,
        "allocations": [[a, n] for a, n in allocator.regions],
        "us_ips": {"size": len(us_ips), "sha256": sha(us_ips), "round_trip": True},
        "jp_ips": {"size": len(jp_ips), "sha256": sha(jp_ips), "round_trip": True},
        "emulator_validation": "not run; no native scene capture or Mesen execution",
        "limits": [
            "Les racines 0F/FE, métadonnées source, commandes et largeurs ont été vérifiées.",
            "Les sauts F8:06, les terminateurs FE et les IPS US/JP ont été vérifiés structurellement.",
            "Les nouveaux champs restent des brouillons ; aucune validation native en jeu n'est revendiquée.",
        ],
    }
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PASS", len(changes), "dialogues; US/JP IPS round-trip; SHA256", sha(result))


if __name__ == "__main__":
    main()
