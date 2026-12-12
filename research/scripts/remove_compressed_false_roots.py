from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
root=Path('outputs/treasure_hunter_fr');rom=Path('work/roms/en.sfc').read_bytes();project=json.loads((root/'projet_fr.json').read_text(encoding='utf-8'));targets={0x2f828e:0xdf8020,0x2f858c:0xdf8020,0x2f8c9e:0xdf89be};evidence=[]
for offset,cpu in targets.items():
 row=next(e for e in project['entries'] if e['offset']==offset);assert not row['french']
 start=((cpu>>16)&127)*32768+(cpu&32767);raw,n=decompress(rom,start);native=Path(f'work/emulation/alpha19_native_codec/decoded_{cpu:06X}_7FA000.bin').read_bytes();assert raw==native and start<=offset<start+n
 evidence.append(dict(offset=offset,reason='Candidate lies inside a native compressed graphics stream, not an event script.',resource_start=start,compressed_bytes=n,decoded_bytes=len(raw),native_source=f'{cpu:06X}',decoded_sha256=hashlib.sha256(raw).hexdigest(),native_run='alpha19_native_codec',french_was_empty=True))
p=root/'dialog_source_roots.json';v=json.loads(p.read_text(encoding='utf-8'));assert len(set(v['offsets'])&set(targets))==3;v['offsets']=[o for o in v['offsets'] if o not in targets];v['rejected_roots']+=evidence;p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
Path('work/compressed_false_roots_verified.json').write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8');print('Removed 3 false roots, no French lost')
