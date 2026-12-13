from pathlib import Path
import sys,json
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
x=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))
next(e for e in x['assets'] if e['id']=='N001.message')['french']='<F8:1E>'+'W'*28
rom,report=p.build_project(Path('work/roms/en.sfc').read_bytes(),x)
Path('work/alpha28_announcement_max.sfc').write_bytes(rom)
Path('work/alpha28_announcement_max.build.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
