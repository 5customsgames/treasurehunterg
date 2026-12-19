#!/usr/bin/env python3
"""Check that the French intro and end credits are present in the compiled ROM."""
import argparse, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/'outputs'/'treasure_hunter_fr'
sys.path.insert(0,str(ROOT))
from thg_codec import load_rom
from thg_project import build_project,make_ips,apply_ips
import thg_cine

def tilemap(buf,idx):
    return thg_cine.dec_at(buf,thg_cine.stream_off(idx,buf))[0]

def check_line(tm,row,text,top,bottom,marker=False):
    if marker:text=('\x06'+text) if row==0 else (text+'\x06')
    col=(32-len(text))//2
    for i,ch in enumerate(text):
        t=thg_cine.GUIL if ch=='\x06' else top[ch]
        b=0 if ch=='\x06' else bottom[ch]
        assert tm[row*64+2*(col+i)]==t,(row,ch,'top')
        assert tm[(row+1)*64+2*(col+i)]==b,(row,ch,'bottom')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('english');ap.add_argument('--japanese')
    args=ap.parse_args()
    _,us=load_rom(args.english)
    project=json.loads((ROOT/'projet_fr.json').read_text(encoding='utf-8'))
    assert project.get('intro',{}).get('lines'),'intro missing'
    assert project.get('credits',{}).get('lines'),'credits missing'
    fr,report=build_project(us,project)
    cinema=report.get('cinema') or {}
    assert cinema.get('intro',{}).get('lines')==len(project['intro']['lines'])
    assert cinema.get('credits',{}).get('lines')==len(project['credits']['lines'])
    it,ct=tilemap(fr,3),tilemap(fr,4)
    _,ti,bi,_=thg_cine._font_for(us,list(thg_cine.INTRO_POOL),list(project['intro']['lines'].values()),thg_cine.INTRO_LINE_MAX,'intro')
    _,tc,bc,_=thg_cine._font_for(us,list(thg_cine.CREDITS_POOL),list(project['credits']['lines'].values()),thg_cine.CREDITS_LINE_MAX,'credits',extra=('\x06',))
    for row,text in project['intro']['lines'].items():check_line(it,int(row),text,ti,bi)
    for row,text in project['credits']['lines'].items():check_line(ct,2*int(row),text,tc,bc,int(row) in (0,3))
    print('PASS intro:',len(project['intro']['lines']),'lignes')
    print('PASS crédits:',len(project['credits']['lines']),'lignes')
    if args.japanese:
        _,jp=load_rom(args.japanese,True)
        assert apply_ips(us,make_ips(us,fr))==fr
        assert apply_ips(jp,make_ips(jp,fr))==fr
        print('PASS IPS US et JP')

if __name__=='__main__':main()
