from pathlib import Path
import sys,hashlib,subprocess,json
from PIL import Image
out=Path(__file__).resolve().parent
tmp=Path('work/test48').resolve()
tmp.mkdir(parents=True,exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
exe,rom,state=[Path(x).resolve() for x in sys.argv[1:4]]
data=rom.read_bytes()
assert sha(data)=='aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
assert sha(state.read_bytes())=='68757d3719854ad24c692a32e7830604cb1efed293df517f4ad3f55c50c7cb87'
(tmp/'en.sfc').write_bytes(data)
items=[x for x in json.loads((out.parent/'audit47/inventaire.json').read_bytes()) if x['type']=='combat']
for case in sys.argv[4:] or ['base']+sorted(set(sum([x['ids_combat'] for x in items],[]))):
 assert case=='base' or case in sum([x['ids_combat'] for x in items],[])
 folder=tmp/case
 folder.mkdir(exist_ok=True)
 lua=(out/'probe.lua').read_text().replace('@STATE',state.as_posix()).replace('@OUT',folder.as_posix()).replace('@ID','-1' if case=='base' else '0x'+case)
 (tmp/'run.lua').write_text(lua)
 proc=subprocess.run([exe,'--testRunner','--enableStdout','--snes.port1.type=SnesController','--timeout=30','run.lua','en.sfc'],cwd=tmp,capture_output=True,timeout=45,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
 (folder/'log.txt').write_bytes(proc.stdout+proc.stderr)
 lines=[s for s in proc.stdout.decode(errors='replace').splitlines() if s.startswith('A48 ')]
 print(case,proc.returncode,lines[:10],flush=True)
 if proc.returncode or not lines:print(proc.stdout[-600:]);break
 assert proc.returncode==0 and lines[-1].endswith(' end')
 rec=next((x for x in items if case in x['ids_combat']),None)
 target=rec['cpu'] if rec else '84F894'
 assert any('render 0A '+target in s for s in lines)
 assert any('read '+target+' F8' in s for s in lines)
 pic=Image.open(folder/'80.ppm')
 pic.save(out/(case+'.png'))
 result=dict(case=case,expected=target,english=rec['english'] if rec else 'default',japanese=rec['japanese'] if rec else None,trace=lines,exit=proc.returncode,rom=sha(data),state=sha(state.read_bytes()),mesen=sha(exe.read_bytes()),script=sha(lua.encode()),png=sha((out/(case+'.png')).read_bytes()))
 (out/(case+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')

