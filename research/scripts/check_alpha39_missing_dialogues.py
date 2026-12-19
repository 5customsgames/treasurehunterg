#!/usr/bin/env python3
"""Validate the eight Alpha 39 dialogue additions against both original ROMs."""
import argparse, json, hashlib, sys
from pathlib import Path
PROJECT_DIR=Path(__file__).resolve().parents[2]/'outputs'/'treasure_hunter_fr'
sys.path.insert(0,str(PROJECT_DIR))
from thg_codec import load_rom, french_font
from thg_project import validate_translation, build_project, make_ips, apply_ips

EXPECTED = {'D0A1F40','D0A253A','D0A273E','D0A2BF0','D0A2FF2','D0A30A0','D0A3691','D0A3F20'}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('english')
    ap.add_argument('--japanese',required=True)
    args=ap.parse_args()
    _,us=load_rom(args.english)
    _,jp=load_rom(args.japanese,True)
    project_path=PROJECT_DIR/'projet_fr.json'
    project=json.loads(project_path.read_text(encoding='utf-8'))
    rows={e['id']:e for e in project['entries']}
    assert EXPECTED <= set(rows)
    font=french_font(us)
    for id in sorted(EXPECTED):
        row=rows[id]
        raw,widths=validate_translation(row,us,font)
        off=row['offset']
        assert us[off-1]==0x0f and jp[off-1]==0x0f
        assert us[off:off+row['length']].hex()==row['raw_hex']
        assert row['status']=='draft'
        print('PASS',id,row['english'].strip(),'→',row['french'].replace('\n',' / '),widths)
    fr,report=build_project(us,project)
    us_patch=make_ips(us,fr)
    jp_patch=make_ips(jp,fr)
    assert apply_ips(us,us_patch)==fr
    assert apply_ips(jp,jp_patch)==fr
    print('PASS build',report['translated'],'fields; US/JP IPS round-trip identical; ROM SHA256',hashlib.sha256(fr).hexdigest())

if __name__=='__main__':
    main()
