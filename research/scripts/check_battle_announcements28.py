from pathlib import Path
import sys,json,hashlib,copy
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
import thg_battle_announcements as a
rom=Path('work/roms/en.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));font=p.french_font(rom);built=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes();report=json.loads(Path('work/treasure_hunter_fr_alpha28_candidate.build.json').read_text());d=report['battle_announcement_details'];checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
def reject(fn,label):
 try:fn()
 except ValueError:check(True,label);return
 raise AssertionError(label)
rows=[e for e in project['assets'] if e['family']=='battle_announcements'];check(len(rows)==2 and all(e['category']=='combat_messages' for e in rows),'Two announcements are separate combat message fields')
for row in rows:
 f=next(f for f in a.FIELDS if f[0]==row['id']);item=next(x for x in d['texts'] if x['id']==row['id']);raw,widths=p.validate_asset(row,rom,font)
 check(built[item['body_pc']:item['body_pc']+len(raw)+1]==raw+b'\xff',row['id']+': direct ROM stream matches French and FF')
 check(built[f[1]:f[1]+f[2]]==rom[f[1]:f[1]+f[2]],row['id']+': original source is unchanged')
 check(rom[item['body_pc']:item['body_pc']+len(raw)+1]==b'\xff'*(len(raw)+1),row['id']+': allocation occupies verified blank source')
 check(a.TEXT_REGION[0]<=item['body_pc'] and item['body_pc']+len(raw)+1<=a.TEXT_REGION[1],row['id']+': text stays in bounded English bank84 text region')
 check(built[f[3][0]]==(item['body_cpu']&255) and built[f[3][1]]==((item['body_cpu']>>8)&255),row['id']+': only native short pointer operands target relocated text')
 check(bool(row['japanese']) and row['jp_alignment']=='same_offset_native_pointer',row['id']+': Japanese source retained')
check(built[0x27797]==built[0x277b2]==0x84,'Both bank bytes including shared conditional path stay84')
allowed={x for f in a.FIELDS for x in f[3]};check(all(x==y or i+0x2778c in allowed for i,(x,y) in enumerate(zip(rom[0x2778c:0x277c0],built[0x2778c:0x277c0]))),'All announcement setup opcodes and other operands preserved')
check(built[a.HOOK:a.HOOK+4]==b'\x22'+d['helper_cpu'].to_bytes(3,'little'),'Hook targets allocated context helper')
check(built[d['helper_pc']:d['helper_pc']+4]==a.ORIGINAL,'Helper begins by calling original centering routine')
check(d['helper_pc']//32768==0x7f and d['columns_pc']//32768==0x7f,'Code and numeric columns share reserved FF bank with inventory allocator')
for value in range(256):
 col=built[d['columns_pc']+value];text=rows[0]['french'].replace('<F8:0401F30100>',str(value));width=p.encoded_widths(p.encode(text),rom,font)[0];expected=max(0,min(15,(248-width)//16));check(0<=col<=15 and col==expected,'Numeric value '+str(value)+' has exact measured and bounded native column')
row=copy.deepcopy(rows[0]);row['french']=row['french'].replace('<F8:0401F30100>','');reject(lambda:p.validate_asset(row,rom,font),'Missing numeric variable rejected')
row=copy.deepcopy(rows[0]);row['french']=row['french'].replace('0401F30100','0402F30100');reject(lambda:p.validate_asset(row,rom,font),'Changed numeric mode rejected')
row=copy.deepcopy(rows[1]);row['french']='Texte<F8:1E>';reject(lambda:p.validate_asset(row,rom,font),'Centering command moved from beginning rejected')
row['french']='<F8:1E>Un\nDeux';reject(lambda:p.validate_asset(row,rom,font),'Multiline announcement rejected')
row['french']='<F8:1E>'+'W'*29;reject(lambda:p.validate_asset(row,rom,font),'Overwide announcement rejected')
for at in [a.HOOK,a.SETUP,a.FIELDS[0][1],a.FIELDS[1][1]]:
 tampered=bytearray(rom);tampered[at]^=1;reject(lambda:a.guard(tampered),'Source guard detects changed byte at '+hex(at))
none=copy.deepcopy(project)
for e in none['assets']:
 if e['family']=='battle_announcements':e['french']=''
check(p.build_project(rom,none)[0]==Path('work/treasure_hunter_fr_alpha28_tutorials_only.sfc').read_bytes(),'Empty announcements reproduce preceding tutorial candidate byte-for-byte')
for chosen in ['N000.message','N001.message']:
 partial=copy.deepcopy(none);next(e for e in partial['assets'] if e['id']==chosen)['french']=next(e for e in rows if e['id']==chosen)['french'];out,meta=p.build_project(rom,partial)
 other=next(f for f in a.FIELDS if f[0]!=chosen);check(all(out[x]==rom[x] for x in other[3]),chosen+': unselected native pointer stays original')
 check(len(meta['battle_announcement_details']['texts'])==1,chosen+': helper recognizes only selected announcement')
 name='work/alpha28_partial_'+chosen[:4];Path(name+'.sfc').write_bytes(out);Path(name+'.build.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
minimal=copy.deepcopy(project)
for e in minimal['entries']+minimal['assets']:e['french']=''
next(e for e in minimal['assets'] if e['id']=='N001.message')['french']=rows[1]['french'];out,meta=p.build_project(rom,minimal)
check(meta['translated']==1 and meta['battle_announcement_details'] and meta['inventory_command_details'] is None,'One announcement builds without any inventory or other translation')
helper=meta['battle_announcement_details'];check(not any(x<=helper['helper_pc']<x+n for x,n in meta['allocations']),'Generic text allocator does not collide with announcement-only reserved code bank')
Path('work/alpha28_announcement_only.sfc').write_bytes(out);Path('work/alpha28_announcement_only.build.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
for name,level,cols in [('alpha28_announcements_compiled',1,[8,4]),('alpha28_announcements_compiled255',255,[7,4])]:
 root=Path('work/emulation')/name;m=json.loads((root/'run_manifest.json').read_text());check(m['rom_sha256']==hashlib.sha256(built).hexdigest() and m['exit_code']==0 and m['completed_frames']=='53120',name+': exact native candidate completed')
 traces=[json.loads(line) for line in (root/'announcement_center_registers.jsonl').read_text().splitlines()];check(len(traces)==2 and all(x['preserved'] for x in traces),name+': native register and DP preservation')
 check([x['column'] for x in traces]==cols,name+': exact selected centering columns')
 calls=[json.loads(line) for line in (root/'battle_announcements.jsonl').read_text().splitlines() if '"stage":"entry"' in line];check(calls[0]['level']==level,name+': correct native numeric source')
old=json.loads(Path('work/projet_fr_before_announcements28.json').read_text(encoding='utf-8'));prior={e['id']:e['french'] for e in old['entries']+old['assets']};check(all(e['french']==prior[e['id']] for e in project['entries']+project['assets'] if e['id'] in prior),'All previous French edits preserved')
report={'candidate_sha256':hashlib.sha256(built).hexdigest(),'count':len(checks),'checks':checks,'details':d,'limits':['Level255 is an injected display-width fixture','Native partial and announcement-only results are in verification_retouches_annonces28.json','No full-game playthrough or exhaustive other centered-context coverage']}
Path('outputs/treasure_hunter_fr/verification_annonces_combat28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'announcement integration checks')
