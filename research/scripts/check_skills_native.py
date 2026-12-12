import json,csv,hashlib
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha07.sfc');source=Path('work/roms/en.sfc').read_bytes();assert source[0x159ea:0x159ee]==bytes([0,16,32,48])
cases=[]
for run,actor,first,count in [('alpha07_red_final',0,0x8b,5),('alpha07_blue_final',1,0x93,5),('alpha07_magic1_final',0,0x9b,8),('alpha07_magic2_final',0,0xa3,8),('alpha07_magic3_final',0,0xab,8)]:
 folder=Path('work/emulation')/run;m=json.loads((folder/'run_manifest.json').read_text());assert m['rom_sha256']==sha(rom) and m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 rows=list(csv.DictReader((folder/'skills_trace.tsv').open(),delimiter='\t'));key='red' if actor==0 else 'blue';expected=bytes(range(first,first+count)).hex().upper()
 assert rows and all(int(row[key+'_count'])==count and row[key+'_skills'].startswith(expected) for row in rows)
 frames=[22200,22300,22400,22500,22700,22800,22900,23000][:count]
 cases.append(dict(run=run,manifest=m,trace_sha256=sha(folder/'skills_trace.tsv'),frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},table_slots=list(range(first-0x8b,first-0x8b+count))))
report=dict(version='alpha07',built_rom_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),native_evidence=dict(menu_gate_pc='0107AA',skill_reader_pc='015A8D',offset_table_pc='0159EA',actor_offsets=[0,16,32,48],counts_wram='7E1D26..29',skills_wram='7E1D2A + actor offset'),cases=cases,distinct_pairs_reviewed=34,observations=['All five technique names/descriptions fit the native menu','All five trap names/descriptions fit the native menu','All 24 spell names/descriptions fit through three eight-spell scrolling lists','Costs retain their native position and the names do not overlap them'],limitations='WRAM-only fixtures, not natural learning. Spell text is carried by Red for layout testing, not a valid claim of character ownership. Casting, target areas, SP costs in combat, all party contexts and original scenes remain unverified.')
(r/'verification_competences.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS five skill fixtures stable; 34 name/description pairs reviewed')
