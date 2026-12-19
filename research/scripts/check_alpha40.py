"""Reproduce the Alpha 40 dialogue, place-label and IPS checks.

Run from the repository root with the exact original US and JP ROMs:
python research/scripts/check_alpha40.py --us work/roms/en.sfc --jp work/roms/jp.sfc \
  --fr work/build40/fr.sfc --us-ips work/build40/us.ips --jp-ips work/build40/jp.ips
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path("outputs/treasure_hunter_fr").resolve()
sys.path.insert(0, str(ROOT))
from thg_bases import identify_path
from thg_codec import french_font, load_rom
from thg_lz import decompress
from thg_project import apply_ips, validate_translation
import thg_cine
import thg_places
import thg_places_banners

NEW_IDS = """D02938C D029DBB D05D513 D05D535 D05D553 D05D569 D05D5B7 D05D60E
D05D6D7 D05D6F9 D05DCC6 D05E488 D05E534 D05E8F5 D05E9CF D05E9F6
D05EA6D D05EA8D D05EAAB D05EB0E D0A401B D0A6476 D0ABAC4 D0AE702
D0AE7A7 D0B138D D0B1479 D0B16BF D0B84E7 D0B872F""".split()

def main():
    ap = argparse.ArgumentParser()
    for name in ("us", "jp", "fr", "us-ips", "jp-ips"):
        ap.add_argument("--" + name, required=True)
    args = ap.parse_args()
    _, us = load_rom(args.us)
    _, jp = load_rom(args.jp, True)
    fr = Path(args.fr).read_bytes()
    us_ips = Path(args.us_ips).read_bytes()
    jp_ips = Path(args.jp_ips).read_bytes()
    project = json.loads((ROOT / "projet_fr.json").read_text(encoding="utf-8"))
    roots = json.loads((ROOT / "dialog_source_roots.json").read_text(encoding="utf-8"))
    build = json.loads((ROOT / "treasure_hunter_fr_alpha40.build.json").read_text(encoding="utf-8"))

    assert len(fr) == 4 * 1024 * 1024
    assert apply_ips(us, us_ips) == fr
    assert apply_ips(jp, jp_ips) == fr
    print("PASS IPS US et JP reconstruisent la même ROM française")

    entries = {row["id"]: row for row in project["entries"]}
    font = french_font(us)
    for identifier in NEW_IDS:
        row = entries[identifier]
        assert us[row["offset"] - 1] == jp[row["offset"] - 1] == 0x0F
        validate_translation(row, us, font)
    assert len(NEW_IDS) == 30
    assert all(int(identifier[1:], 16) in roots["offsets"] for identifier in NEW_IDS)
    print("PASS 30 nouvelles racines 0F/FE et largeurs")

    labels = [row for row in project["assets"] if row["family"] == "place_labels"]
    assert len(labels) == 28
    for row in labels:
        thg_places.validate_text(row["id"], row["french"])
    place_change = next(row for row in build["changes"] if row.get("family") == "place_labels")
    place_map, _ = decompress(fr, place_change["resource"])
    for index in range(28):
        row = next(item for item in labels if item["id"] == f"P{index:03d}.name")
        assert thg_places.source_text(place_map, index) == row["french"]
    print("PASS 28 noms de lieux décodés à l’identique depuis la ROM")

    assert project["place_banners_active"] is False
    assert fr[thg_places_banners.BLOCK:thg_places_banners.BLOCK + thg_places_banners.CAPACITY] == us[thg_places_banners.BLOCK:thg_places_banners.BLOCK + thg_places_banners.CAPACITY]
    print("PASS pool des bannières non vérifiées laissé intact")

    assert len(thg_cine.dec_at(fr, thg_cine.stream_off(3, fr))[0]) > 0
    assert len(thg_cine.dec_at(fr, thg_cine.stream_off(4, fr))[0]) > 0
    assert build["cinema"]["intro_lines"] == 20
    assert build["cinema"]["credits_lines"] == 31
    print("PASS introduction et crédits de fin conservés")

if __name__ == "__main__":
    main()
