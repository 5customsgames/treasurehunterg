from pathlib import Path
import hashlib,json,shutil,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha21_candidate.sfc');rom_sha=sha(rom)
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2774 and len(p['assets'])==737 and sum(bool(e['french']) for e in p['entries']+p['assets'])==3496 and not p.get('orphaned_entries')
for filename in ['verification_construction.json','verification_graphismes.json','verification_lieux.json','verification_titre.json','verification_credits.json']:assert json.loads((r/filename).read_text(encoding='utf-8'))['built_sha256']==rom_sha
editor=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert len(editor['checks'])==36 and all(sha(r/f)==h for f,h in editor['files_sha256'].items())
runs=[]
for name in ['alpha21_credit_text_final','alpha21_credit_text_up']:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['rom_sha256']==rom_sha and m['exit_code']==0 and m['completed_frames']=='2420';runs.append({'run':name,'manifest':m,'screenshot_sha256':sha(d/'frame02400.png')})
evidence={'version':'alpha21','base_build_sha256':rom_sha,'native_runs':runs,'title':{'wording':['NOUVEAU JEU','CONTINUE'],'same_font':True,'new_game_width':87,'capacity':96},'credits':{'lines':['Traduction Française','5CUSTOMS'],'widths':[74,33],'font_reference':'Original tiny THG English Release font','logo_enabled':False},'limitations':['Title, tiny-font reconstruction and both cursor positions verified.','Earlier gameplay/save tests retain their original version scope. Full playthrough and remaining text paths are not complete.']};(r/'verification_emulation.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';f.write_text(f.read_text(encoding='utf-8').replace('Le curseur, les crédits et les logos restent intacts.', 'Le curseur et les autres logos restent intacts ; les deux lignes de crédits\nsont personnalisées en alpha 0.21.'),encoding='utf-8')
for extension in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha21_candidate.'+extension),r/('treasure_hunter_fr_alpha21.'+extension))
files=list(json.loads((r/'manifest_files.json').read_text(encoding='utf-8')))
files=[name.replace('alpha20.','alpha21.') for name in files]
for name in ['thg_credits.py','verification_credits.json']:
 if name not in files:files.append(name)
assert len(files)==36 and 'thg_interface.py' not in files
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha21.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:
 assert len(z.namelist())==37 and not any(n.lower().endswith(('.sfc','.smc','.srm')) for n in z.namelist());z.extractall('work/package_check_alpha21')
print('Packaged',archive.stat().st_size,'bytes; ROM SHA256',rom_sha)
