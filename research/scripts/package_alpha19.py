from pathlib import Path
import hashlib,json,shutil,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha19_candidate.sfc');rom_sha=sha(rom)
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2774 and len(p['assets'])==730 and sum(bool(e['french']) for e in p['entries']+p['assets'])==3489 and not p.get('orphaned_entries')
for filename,key in [('verification_construction.json','built_sha256'),('verification_graphismes.json','built_sha256'),('verification_lieux.json','built_sha256')]:assert json.loads((r/filename).read_text(encoding='utf-8'))[key]==rom_sha
editor=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in editor['files_sha256'].items())
assert len(editor['checks'])==31
runs=[]
for name,frames in [('alpha19_opening_font_final',[3100,3600,9000]),('alpha19_loading_font_final',[2400]),('alpha19_save_final',[30000]),('alpha19_small_font_native_dump',[])]:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['rom_sha256']==rom_sha and m['exit_code']==0 and m['completed_frames']==str(m['expected_frames']);runs.append({'run':name,'manifest':m,'screenshots_sha256':{str(n):sha(d/f'frame{n:05d}.png') for n in frames}})
fixtures=json.loads(Path('work/small_font_fixture_manifest.json').read_text(encoding='utf-8'))
for row in fixtures:
 name='alpha19_'+row['name'];d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['rom_sha256']==row['rom_sha256'] and m['exit_code']==0 and m['completed_frames']=='30020';row['manifest']=m;row['screenshot_sha256']=sha(d/'frame30000.png')
evidence={'version':'alpha19','base_build_sha256':rom_sha,'native_runs':runs,'small_font_fixtures':fixtures,'limitations':['Opening, natural save UI and title load UI only; not a full playthrough.','Font fixtures replace only location slot0; not natural visits of28 locations.','B069 previously tested through native name lookup; original encounter and other consumers remain unverified.','Remaining graphical text, all menus and every battle path are not certified.']}
(r/'verification_emulation.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for src,dst in [('alpha19_save_final/frame30000.png','apercu_sauvegarde_fr.png'),('alpha19_loading_font_final/frame02400.png','apercu_chargement_fr.png'),('alpha19_opening_font_final/frame03100.png','apercu_intro_fr.png')]:shutil.copyfile(Path('work/emulation')/src,r/dst)
for extension in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha19_candidate.'+extension),r/('treasure_hunter_fr_alpha19.'+extension))
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','thg_graphics.py','thg_places.py','thg_lz.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha19.ips','treasure_hunter_fr_alpha19.build.json','verification_construction.json','verification_editeur.json','verification_graphismes.json','verification_lieux.json','verification_emulation.json','apercu_intro_fr.png','apercu_sauvegarde_fr.png','apercu_chargement_fr.png','apercu_lieux_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha19.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:
 assert len(z.namelist())==30 and not any(n.lower().endswith(('.sfc','.smc','.srm')) for n in z.namelist());z.extractall('work/package_check_alpha19')
print('Packaged',archive.stat().st_size,'bytes; ROM SHA256',rom_sha)
