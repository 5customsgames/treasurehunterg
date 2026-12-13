from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,sys,json,struct,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
import thg_battle_tutorials as t
source=Path('work/roms/en.sfc').read_bytes();candidate=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));rows=[e for e in project['entries'] if e['id'] in t.IDS];jobs=[]
for row in rows:
 rom=bytearray(candidate);body=0x3e0000;raw=p.encode(row['french'])+p.jump(0x2fb92);assert rom[body:body+len(raw)]==b'\xff'*len(raw)
 rom[body:body+len(raw)]=raw;rom[0x2fb67:0x2fb6c]=p.jump(body)
 rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
 path=Path('work/diagnostics')/('tutorial28_'+row['id']+'.sfc');path.write_bytes(rom)
 jobs.append((row,path,hashlib.sha256(rom).hexdigest()))
def run(job):
 row,path,h=job;name='alpha28_render_'+row['id'];cmd=[sys.executable,'-X','utf8','work/run_mesen.py',name,str(path),'54620','inventory_action','53170','work/emulation/alpha25_cave_center_up/route.state','52340','menu_codec','world_idle','inventory_first_78','inventory_both','inventory_flow_cancel_all']
 result=subprocess.run(cmd,capture_output=True,text=True,timeout=80);assert result.returncode==0,(name,result.stdout,result.stderr)
 root=Path('work/emulation')/name;m=json.loads((root/'run_manifest.json').read_text());assert m['rom_sha256']==h and m['completed_frames']=='54620' and m['exit_code']==0
 trace={int(line.split('\t')[1],16) for line in (root/'trace.tsv').read_text().splitlines()};assert 0xfc8000 in trace and 0x85fb92 in trace,name
 return {'id':row['id'],'french':row['french'],'run':name,'manifest':m,'screenshot':'frame54600.png'}
finished=[]
with ThreadPoolExecutor(max_workers=3) as pool:
 for future in as_completed([pool.submit(run,job) for job in jobs]):
  row=future.result();finished.append(row);print('Rendered',len(finished),'/30',row['id'],flush=True)
report={'base_candidate_sha256':hashlib.sha256(candidate).hexdigest(),'runs':sorted(finished,key=lambda row:row['id']),'limits':['Each diagnostic ROM forces the selected text through the observed two-line combat balloon at source02FB67','This tests rendering of all30 translations, not the original trigger conditions for every tutorial','Manual screenshot inspection still required']}
Path('work/battle_tutorial_renders28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
