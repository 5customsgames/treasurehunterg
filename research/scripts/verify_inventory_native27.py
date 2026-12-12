from pathlib import Path
import hashlib,json
from PIL import Image,ImageChops
root=Path('work/emulation');rom=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes()
sha=hashlib.sha256(rom).hexdigest();details=json.loads(Path('work/treasure_hunter_fr_alpha27_candidate.build.json').read_text())['inventory_command_details']
checks=[];runs=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
for name,frame,index in [('world_potion',25220,1),('world_custom',25420,3),('use',25320,3),('give',25420,3),('discard',25420,3),('battle_cancel',54420,None),('partial_frog',53820,None)]:
 p=root/('alpha27_current_'+name);m=json.loads((p/'run_manifest.json').read_text())
 expected=hashlib.sha256(Path('work/alpha27_partial_equip.sfc').read_bytes()).hexdigest() if name=='partial_frog' else sha
 check(m['rom_sha256']==expected and m['exit_code']==0 and int(m['completed_frames'])==frame,name+': exact ROM and completed native run')
 check(hashlib.sha256((p/'run.lua').read_bytes()).hexdigest()==m['script_sha256'],name+': executed Lua hash')
 traces=[json.loads(line) for line in (p/'inventory_exit_dp.jsonl').read_text().splitlines()]
 check(bool(traces) and all(t['preserved'] for t in traces),name+': observed hook registers and DP preserved')
 if index is not None:
  a=details['data_addresses'][index];v=(p/'snesVideoRam.bin').read_bytes()
  check(v[0xe000:0xf000]==rom[a:a+4096],name+': exact expected native font page')
 runs.append({'name':name,'manifest':m,'observed_hooks':len(traces)})
for name,control,frame,counts in [('use','alpha27_exit_world_use_control24',25300,[7,8]),('give','alpha27_give_cancel_control24',25400,[7,9]),('discard','alpha27_discard_control24',25400,[7,8]),('battle_cancel','alpha27_battle_cancel_control24',54400,[8,8])]:
 p=root/('alpha27_current_'+name);c=root/control
 w=(p/'snesWorkRam.bin').read_bytes();cw=(c/'snesWorkRam.bin').read_bytes()
 check(list(w[0x1c30:0x1c32])==counts and w[0x1c30:0x1d16]==cw[0x1c30:0x1d16],name+': inventory block exactly matches control')
 check((p/'snesVideoRam.bin').read_bytes()==(c/'snesVideoRam.bin').read_bytes(),name+': full final VRAM equals control')
 check(ImageChops.difference(Image.open(p/f'frame{frame}.ppm'),Image.open(c/f'frame{frame}.ppm')).getbbox() is None,name+': final screenshot equals control')
report={'candidate_sha256':sha,'checks':checks,'count':len(checks),'runs':runs,'limits':['Diagnostic injected items, not natural acquisition','No complete playthrough or exhaustive text coverage','Queue coalescing still needs a dedicated native observation','Battle exit font compared with control; other native graphics reuse this page','Partial frog screenshot inspected: USE/HAND/TOSS/DROP preserved']}
Path('outputs/treasure_hunter_fr/verification_inventaire_native27.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS',len(checks),'native inventory checks; SHA256',sha)
