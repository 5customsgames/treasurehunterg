from pathlib import Path
import hashlib,json
from PIL import Image,ImageChops
root=Path('work/emulation');rom=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes();sha=hashlib.sha256(rom).hexdigest()
d=json.loads(Path('work/treasure_hunter_fr_alpha27_candidate.build.json').read_text())['inventory_command_details'];cpu=lambda p:((0x80+p//32768)<<16)|0x8000|(p%32768)
checks=[];runs=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
for name,frame,battle,seeded in [('alpha27_queue_normal',25420,False,False),('alpha27_queue_seeded_all',25420,False,True),('alpha27_queue_root_seeded',24920,False,True),('alpha27_queue_battle_seeded',54420,True,True)]:
 p=root/name;m=json.loads((p/'run_manifest.json').read_text());rows=[json.loads(line) for line in (p/'inventory_queue.jsonl').read_text().splitlines()]
 check(m['rom_sha256']==sha and m['exit_code']==0 and int(m['completed_frames'])==frame,name+': native run completed on exact candidate')
 check(hashlib.sha256((p/'run.lua').read_bytes()).hexdigest()==m['script_sha256'],name+': executed Lua hash')
 pending={};changed=[];variant=cpu(d['data_addresses'][0 if battle else 1]);normal=cpu(d['data_addresses'][2 if battle else 3])
 for row in rows:
  if row['stage']=='enter':pending[row['hook']]=row
  elif row['stage']=='leave':
   before=pending.pop(row['hook']);font=[j for j in row['jobs'] if j['dest']==0x7000 and j['size']==4096 and j['mode']==0x1801]
   if row['hook']==d['hooks'][2]['hook_cpu']:
    check(row['jobs']==before['jobs'],name+': inactive root-close preserves queue')
   elif before['count']==0 and row['count']==0:
    check(row['jobs']==before['jobs'],name+': inactive modal-close preserves queue')
   else:
    target=variant if row['hook']==d['hooks'][0]['hook_cpu'] else normal
    check(len(font)==1 and font[0]['source']==target,name+': one latest-context font job after helper')
    if before['count']:
     check(row['count']==before['count'] and row['generation']==before['generation'],name+': coalescing replaces source without adding a transfer')
     changed.append((before['jobs'],row['jobs']))
 transfers=[r for r in rows if r['stage']=='dma']
 check(len(transfers)==3 and [r['source'] for r in transfers]==[variant,normal,normal] and all(r['size']==4096 for r in transfers),name+': exactly three hardware font uploads with correct context order')
 check(len({r['frame'] for r in transfers})==len(transfers),name+': no duplicate 4KiB font upload in one frame')
 if seeded:check(len(changed)==2,name+': both load and restore coalesced by native helper')
 traces=[json.loads(x) for x in (p/'inventory_exit_dp.jsonl').read_text().splitlines()]
 check(all(t['preserved'] for t in traces) and bool(traces),name+': registers and DP preserved')
 runs.append({'name':name,'manifest':m,'trace':rows})
for name,control,frame in [('alpha27_queue_seeded_all','alpha27_current_world_custom',25400),('alpha27_queue_battle_seeded','alpha27_current_battle_cancel',54400)]:
 p=root/name;c=root/control
 check((p/'snesVideoRam.bin').read_bytes()==(c/'snesVideoRam.bin').read_bytes(),name+': final VRAM equals unseeded run')
 a=Image.open(p/f'frame{frame}.ppm');b=Image.open(c/f'frame{frame}.ppm');diff=ImageChops.difference(a,b)
 if 'battle' in name:
  box=diff.getbbox();check(box==(172,58,178,66),name+': screenshot differs only at one typewriter glyph (22 pixels)')
  check(sum(x!=y for x,y in zip(a.get_flattened_data(),b.get_flattened_data()))==22,name+': quantified dialogue timing difference')
  check(all((p/f).read_bytes()==(c/f).read_bytes() for f in ['snesSpriteRam.bin','snesCgRam.bin']),name+': OAM and palette equal unseeded run')
 else:check(diff.getbbox() is None,name+': final screenshot equals unseeded run')
report={'candidate_sha256':sha,'count':len(checks),'checks':checks,'runs':runs,'limits':['Queue fixtures inject a pending old-context font job before actual native helper execution','No forced NMI at every instruction; generation-change retry is not exhaustively tested','Seeded battle screenshot is one typewriter glyph ahead (22 pixels); final VRAM, OAM and palette match unseeded run','No full-game playthrough certification']}
Path('outputs/treasure_hunter_fr/verification_file_dma27.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'native DMA queue checks')
