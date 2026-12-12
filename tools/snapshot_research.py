"""Copy research source/data, never ROMs or local emulator/state directories."""
from pathlib import Path
import hashlib,json,shutil,zipfile
ROOT=Path(__file__).resolve().parents[1]

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
 source=ROOT/'work';target=ROOT/'research';target.mkdir(exist_ok=True)
 files=[]
 for path in sorted(source.iterdir(),key=lambda p:p.name):
  if not path.is_file() or path.suffix.lower() not in ('.py','.lua','.json','.txt'):continue
  kind='scripts' if path.suffix.lower() in ('.py','.lua') else 'notes' if path.suffix.lower()=='.txt' else 'catalog_history' if path.stat().st_size>1000000 else 'reports'
  dest=target/kind/path.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(path,dest)
  files.append(dict(source='work/'+path.name,path=dest.relative_to(ROOT).as_posix(),bytes=dest.stat().st_size,sha256=sha(dest)))
 evidence=[('alpha26_switch_battle_frog_final','frame53800.png'),('alpha26_battle_frog_control24','frame53800.png'),('alpha26_switch_world_potion_final','frame25200.png'),('alpha26_switch_to_custom_final','frame25200.png'),('alpha26_switch_to_config_fixed','frame25200.png'),('alpha25_cave_center_up','frame52330.png'),('alpha25_first_battle','frame53140.png'),('alpha25_battle_menu_hold','frame53500.png'),('alpha25_battle_frog_fr','frame53800.png'),('alpha25_battle_frog_control24','frame53800.png'),('alpha25_all_inventory_fr_probe','frame25200.png'),('alpha25_potion_fr_probe','frame25200.png'),('alpha25_boots_fr_probe','frame25200.png')]
 for name,frame in evidence:
  for filename in (frame,'run_manifest.json','run.lua','route_frame.txt','inventory_dp_trace.jsonl','codec_calls.tsv'):
   path=source/'emulation'/name/filename
   if not path.exists():continue
   dest=target/'evidence'/name/filename;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,dest)
   files.append(dict(source=path.relative_to(ROOT).as_posix(),path=dest.relative_to(ROOT).as_posix(),bytes=dest.stat().st_size,sha256=sha(dest)))
 (target/'SNAPSHOT.json').write_text(json.dumps(dict(date_client='2026-12-13',files=files,exclusions=['ROMs, SRAM, savestates, emulator, binary/intermediate files and recursive work subdirectories.'],warning='Historical research includes invalidated and non-idempotent experiments. See HANDOFF.md.'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 product=ROOT/'outputs/treasure_hunter_fr';manifest=json.loads((product/'manifest_files.json').read_text(encoding='utf-8'));assert manifest and all(sha(product/n)==h for n,h in manifest.items())
 for archive in product.glob('Atelier*.zip'):
  with zipfile.ZipFile(archive) as z:
   assert not any(Path(n).suffix.lower() in ('.sfc','.smc','.rom','.srm','.sav','.state') for n in z.namelist()),archive.name
 print('Copied',len(files),'research/evidence files;',sum(f['bytes'] for f in files),'bytes;',len(manifest),'product hashes match; released ZIPs contain no ROM/save files')

if __name__=='__main__':main()
