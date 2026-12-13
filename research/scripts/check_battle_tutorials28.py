from pathlib import Path
import sys,json,copy,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
import thg_battle_tutorials as t
from thg_codec import encode
rom=Path('work/roms/en.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));font=p.french_font(rom);checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
def reject(fn,label):
 try:fn()
 except ValueError:check(True,label);return
 raise AssertionError(label)
rows=[e for e in project['entries'] if e['id'] in t.IDS];built=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes()
check(len(rows)==30 and all(e['category']=='tutorials' for e in rows),'All 30 additional guarded roots are in Tutorials')
check(all(e['japanese'] and e['jp_raw_hex'] and e['jp_alignment']=='same_offset_identical_header' for e in rows),'Every added root retains Japanese bytes and identical-header alignment')
for row in rows:
 _,widths=p.validate_translation(row,rom,font);check(len(widths)<=2 and max(widths)<=216,row['id']+': two visible lines within 216px')
 end=row['offset']+row['length']-1;header=next(bytes.fromhex(x[2]) for x in t.SOURCES if x[0]==row['offset'])
 check(built[end]==255 and built[row['offset']-len(header):row['offset']]==header,row['id']+': original script header and final FF preserved')
 next_root=min((x['offset'] for x in rows if x['offset']>end),default=end+8);length=min(7,next_root-end-1)
 check(built[end+1:end+1+length]==rom[end+1:end+1+length],row['id']+': next event header remains unchanged')
row=copy.deepcopy(rows[0]);row['french']='Un\nDeux';p.validate_translation(row,rom,font);check(True,'A one-line English slot permits two lines in its observed two-line window')
row['french']='Un\nDeux\nTrois';reject(lambda:p.validate_translation(row,rom,font),'Third line is rejected even when short')
row['french']='Un\n'+'W'*28;reject(lambda:p.validate_translation(row,rom,font),'Second line exceeding 216px is rejected')
row['french']='Test<F8:0E>';reject(lambda:p.validate_translation(row,rom,font),'Inserted variable commands are rejected')
row['french']='Un\nDeux\nTrois';row['family']='events';row['max_lines']=99;reject(lambda:p.validate_translation(row,rom,font),'Forged family/max_lines cannot bypass ID-based native line limit')
for index,label in [(rows[0]['offset'],'Text source byte'),(rows[0]['offset']-1,'Script header')]:
 tampered=bytearray(rom);tampered[index]^=1;reject(lambda:t.entries(tampered),label+' mismatch is rejected')
no_new=copy.deepcopy(project)
for e in no_new['entries']:
 if e['id'] in t.IDS:e['french']=''
for e in no_new['assets']:
 if e['family']=='battle_announcements':e['french']=''
check(p.build_project(rom,no_new)[0]==Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes(),'Clearing new tutorials and later announcements reproduces released alpha27 byte-for-byte')
partial=copy.deepcopy(no_new);selected=next(e for e in partial['entries'] if e['id']=='D02FB67');selected['french']=next(e for e in rows if e['id']==selected['id'])['french'];out,report=p.build_project(rom,partial)
check(all(out[e['offset']:e['offset']+e['length']]==rom[e['offset']:e['offset']+e['length']] for e in rows if e['id']!=selected['id']),'Editing one battle tutorial preserves all other 29 source slots')
Path('work/alpha28_partial_tutorial.sfc').write_bytes(out)
old=json.loads(Path('work/projet_fr_before_tutorials28.json').read_text(encoding='utf-8'));prior={e['id']:e['french'] for e in old['entries']+old['assets']}
check(all(e['french']==prior[e['id']] for e in project['entries']+project['assets'] if e['id'] in prior),'All previous French edits survived catalog refresh')
run=Path('work/emulation/alpha28_combined_battle_native');manifest=json.loads((run/'run_manifest.json').read_text());h=hashlib.sha256(built).hexdigest()
check(manifest['rom_sha256']==h and manifest['exit_code']==0 and manifest['completed_frames']=='54820','Native combat run completed on exact integrated candidate')
trace={int(line.split('\t')[1],16) for line in (run/'trace.tsv').read_text().splitlines()}
for rid in ['D02FB67','D02FBC5']:
 e=next(e for e in rows if e['id']==rid);body=int.from_bytes(built[e['offset']+2:e['offset']+5],'little');end=p.pc_to_cpu(e['offset']+e['length']-1)
 check(body in trace and end in trace,rid+': native reader reaches allocated text and returns to original FF')
traces=[json.loads(line) for line in (run/'inventory_exit_dp.jsonl').read_text().splitlines()];check(bool(traces) and all(e['preserved'] for e in traces),'Inventory font helper registers/DP preserved during tutorial scenario')
report={'candidate_sha256':h,'count':len(checks),'checks':checks,'native_manifest':manifest,'limits':['Only two of 30 tutorials observed in this natural scenario','Other tutorial conditions and exact unrecognized Japanese kanji still need review','No full-game coverage or completion certification']}
Path('outputs/treasure_hunter_fr/verification_conseils_combat28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'battle tutorial checks')
