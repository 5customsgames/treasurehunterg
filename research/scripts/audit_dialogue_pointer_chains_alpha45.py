#!/usr/bin/env python3
"""Audit the AD 90 map/object table and its 7-byte dialogue/sprite descriptors.

Usage:
  python audit_dialogue_pointer_chains_alpha45.py english.zip --japanese japanese.zip \
      --output verification_alpha45_event_pointer_chain.json

This is a static pointer audit. It records all plausible bank interpretations;
it does not guess the runtime text bank or patch a ROM.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2] / "outputs" / "treasure_hunter_fr"
sys.path.insert(0, str(PROJECT_DIR))
from thg_codec import Decoder, load_rom, SOURCE_SHA256, JP_SHA256, japanese_view, cpu_to_pc

MAP_START = 0x2E1C8
MAP_END = 0x2E786
EXTRA_ARRAYS = [0x1C307]
KNOWN_ROOTS = {0x061AB6, 0x1A53BA, 0x1B538C, 0x2DB3C7}


def descriptor_ok(rom, offset):
    raw = rom[offset:offset + 7]
    if len(raw) != 7 or not (1 <= raw[0] <= 0x20) or raw[1] not in (0x00, 0x80):
        return False
    asset = int.from_bytes(raw[4:7], "little")
    if (asset >> 16) != 0x83 or (asset & 0xFFFF) < 0x8000:
        return False
    try:
        target = cpu_to_pc(asset)
    except ValueError:
        return False
    return 0x18000 <= target < 0x20000


def decode_text_candidate(en, jp, decoder, kanji, pointer, bank):
    if pointer < 0x8000:
        return None
    try:
        target = cpu_to_pc((bank << 16) | pointer)
    except ValueError:
        return None
    if target + 1 >= min(len(en), len(jp), 0x300000):
        return None
    marker = en[target] == 0x0F and jp[target] == 0x0F
    start = target + 1 if marker else target
    try:
        decoded = decoder.decode(start, limit=400)
        jp_text, jp_length = japanese_view(jp, start, kanji, limit=400)
    except (ValueError, KeyError, IndexError):
        return None
    if decoded["opaque"] or decoded["terminator"] not in (0xFE, 0xFF):
        return None
    plain = re.sub(r"<[^>]+>", "", decoded["text"])
    alpha = sum(ch.isalpha() for ch in plain)
    if alpha < 3 or len(plain) > 400:
        return None
    jp_chars = sum(("\u3040" <= ch <= "\u30FF") or ("\u4E00" <= ch <= "\u9FFF") for ch in jp_text)
    jp_chars += len(re.findall(r"<J:[0-9A-F]{3}>", jp_text))
    if jp_chars < 2:
        return None
    return {
        "bank": f"{bank:02X}", "target": f"{target:06X}", "start": f"{start:06X}",
        "marker_0f": marker, "length": decoded["length"],
        "terminator": f"{decoded['terminator']:02X}", "english": decoded["text"],
        "japanese": jp_text, "raw_hex": en[start:start + decoded["length"]].hex(),
        "jp_raw_hex": jp[start:start + jp_length].hex(),
        "references": decoded["refs"], "controls": decoded["controls"]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("english")
    parser.add_argument("--japanese", required=True)
    parser.add_argument("--output", default="verification_alpha45_event_pointer_chain.json")
    args = parser.parse_args()
    _, en = load_rom(args.english)
    _, jp = load_rom(args.japanese, True)
    if len(en) != 0x400000 or len(jp) != 0x300000:
        raise ValueError("Unexpected source ROM size.")
    actual_en_sha = hashlib.sha256(en).hexdigest()
    actual_jp_sha = hashlib.sha256(jp).hexdigest()
    if actual_en_sha != SOURCE_SHA256:
        raise ValueError(f"English ROM SHA-256 mismatch: {actual_en_sha}")
    if actual_jp_sha != JP_SHA256:
        raise ValueError(f"Japanese ROM SHA-256 mismatch: {actual_jp_sha}")
    decoder = Decoder(en)
    kanji_path = PROJECT_DIR / "jp_characters.json"
    kanji = json.loads(kanji_path.read_text(encoding="utf-8")).get("characters", {}) if kanji_path.exists() else {}

    map_entries = []
    targets = set()
    for pos in range(MAP_START, MAP_END - 13):
        if en[pos:pos + 2] != b"\xAD\x90":
            continue
        raw = en[pos:pos + 14]
        pointer = int.from_bytes(raw[2:5], "little")
        target = cpu_to_pc(pointer) if pointer else None
        map_entries.append({
            "offset": f"{pos:06X}", "raw_hex": raw.hex(),
            "object_data_pointer": f"{pointer:06X}" if pointer else None,
            "target_offset": f"{target:06X}" if target is not None else None,
            "trailing_fields_hex": raw[5:].hex()
        })
        if target is not None:
            targets.add(target)

    arrays = []
    for array_start in sorted(targets | set(EXTRA_ARRAYS)):
        records = []
        cursor = array_start
        while cursor + 7 <= 0x300000 and descriptor_ok(en, cursor):
            raw = en[cursor:cursor + 7]
            pointer = int.from_bytes(raw[2:4], "little")
            asset = int.from_bytes(raw[4:7], "little")
            bank_candidates = []
            for bank in range(0x80, 0xE0):
                candidate = decode_text_candidate(en, jp, decoder, kanji, pointer, bank)
                if candidate:
                    bank_candidates.append(candidate)
            records.append({
                "record_offset": f"{cursor:06X}", "mode": raw[0],
                "flags": raw[1], "text_pointer_16": f"{pointer:04X}",
                "sprite_pointer_24": f"{asset:06X}",
                "text_bank_candidates": bank_candidates
            })
            cursor += 7
        if records:
            arrays.append({"array_start": f"{array_start:06X}", "record_count": len(records), "records": records})

    result = {
        "method": "AD 90 map/object entries -> 24-bit array pointers -> 7-byte dialogue/sprite descriptors -> 16-bit text offsets; all candidate text banks retained.",
        "source_sha256": SOURCE_SHA256, "japanese_sha256": JP_SHA256,
        "map_table": {"start": f"{MAP_START:06X}", "end_exclusive": f"{MAP_END:06X}",
                      "entry_count": len(map_entries), "nonzero_pointer_count": sum(bool(x["object_data_pointer"]) for x in map_entries),
                      "entries": map_entries},
        "descriptor_arrays": arrays,
        "reviewed_new_roots": [{"id": f"D{x:06X}", "offset": f"{x:06X}"} for x in sorted(KNOWN_ROOTS)],
        "warning": "The descriptor has no text-bank byte. A plausible English/Japanese decode at one offset is not enough to prove the active bank. Confirm with an in-game Mesen trace before translating ambiguous candidates.",
        "automatic_import": False
    }
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(map_entries)} map/object entries; {sum(a['record_count'] for a in arrays)} descriptors; report written to {args.output}.")


if __name__ == "__main__":
    main()
