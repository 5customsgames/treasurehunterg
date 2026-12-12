from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_project as p
src=Path('work/treasure_hunter_fr_alpha18_candidate.sfc');v=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));e=next(e for e in v['assets'] if e['id']=='C030.message');rom=bytearray(src.read_bytes());rom[0xa1bc3:0xa1bc8]=p.jump(e['offset']);Path('work/diagnostics/alpha18_numeric.sfc').write_bytes(rom)
Path('work/diagnostics/alpha18_numeric_fixture.json').write_text(json.dumps({'diagnostic_only':True,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'entry':'C030.message','offset':hex(e['offset']),'seed':'7E192C..192D=FFFF at frame2900','scope':'Initial dialogue frame, not original combat frame or battle trigger'},indent=2)+'\n')
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');pos=s.index("if len(sys.argv)>4 and sys.argv[4]=='fe_probe':")
s=s[:pos]+'''if len(sys.argv)>4 and sys.argv[4]=='numeric_probe':
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e192c,0xff,emu.memType.snesDebug); emu.write(0x7e192d,0xff,emu.memType.snesDebug) end\\n emu.setInput(buttons,0)')
'''+s[pos:];f.write_text(s,encoding='utf-8')
