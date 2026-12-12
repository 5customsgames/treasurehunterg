from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_project as p
src=Path('work/treasure_hunter_fr_alpha17_candidate.sfc');rom=bytearray(src.read_bytes());target=0x9e4c1;rom[0xa1bc3:0xa1bc8]=p.jump(target);out=Path('work/diagnostics/alpha17_f818.sfc');out.write_bytes(rom)
Path('work/diagnostics/alpha17_f818_fixture.json').write_text(json.dumps({'diagnostic_only':True,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'redirect_initial_dialog_to':hex(target),'wram_seed':{'address':'7E18DF','value':'61','frame':2900},'purpose':'Observe F8:18 name lookup and two-line inventory-full message in initial dialog frame; not original acquisition scene.'},indent=2)+'\n')
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');pos=s.index("if len(sys.argv)>4 and sys.argv[4]=='fe_probe':")
insert='''if len(sys.argv)>4 and sys.argv[4]=='f818_probe':
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e18df,0x61,emu.memType.snesDebug) end\\n emu.setInput(buttons,0)')
'''
s=s[:pos]+insert+s[pos:];f.write_text(s,encoding='utf-8')
