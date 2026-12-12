from pathlib import Path
import json,shutil,hashlib,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rom=Path('work/treasure_hunter_fr_alpha18_candidate.sfc');archive=r/'Atelier_Treasure_Hunter_FR_alpha18.zip';assert not archive.exists()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2777 and sum(bool(x['french']) for x in p['entries']+p['assets'])==3456
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
for ext in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha18_candidate.'+ext),r/('treasure_hunter_fr_alpha18.'+ext))
tests=[]
for name in ['alpha18_opening_final']:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['exit_code']==0 and m['rom_sha256']==sha(rom)
 tests.append({'run':name,'manifest':m,'frames_sha256':{str(n):sha(d/f'frame{n:05d}.png') for n in [3100,3600,9000]}})
report={'version':'alpha18','base_build_sha256':sha(rom),'tests':tests,'combat_evidence':json.loads(Path('work/combat_loot_fix_evidence.json').read_text(encoding='utf-8')),'limitations':'Combat window diagnostics suppress menu renderer and perturb menu/palette. All five loot texts fit; not natural combat/item acquisition/full gameplay validation.'}
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';t=f.read_text(encoding='utf-8').replace('ALPHA 0.17','ALPHA 0.18',1).replace('3 390 champs','3 456 champs').replace('alpha17.ips','alpha18.ips');t+='\nALPHA 0.18\n66 messages de combat traduits et éditables dans leur rubrique distincte.\nNombres variables : largeur maximale prise en compte (3,5 ou8 chiffres).\nMessages de butin à nom variable : flux séparé pour éviter un conflit de\ntampon. Les cinq variantes ont été vues dans une fenêtre native isolée.\nLe diagnostic perturbe les menus ; il ne valide pas un combat normal.\n31 contrôles de construction et25 contrôles éditeur passent.\n';f.write_text(t,encoding='utf-8')
f=r/'notes_techniques.txt';t=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.17','NOTES TECHNIQUES ALPHA 0.18',1);t+='\nALPHA18 : table66 messages85:F565, lecteur82:C7E5. C035..39 utilisent\nfar_stream car le parent dictionnaire avec F8:18 corrompt le tampon.\nF8:04 modes0/1=8bits,2=16bits,3=24bits ; réserve3/5/8 chiffres.\n';f.write_text(t,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.18',built_rom_sha256=sha(rom),total_french_drafts=3456,dialog_candidates=2777);d['dialogs'].update(french_drafts=2774,tutorials_classified=136);d['status_messages_research']={'records':66,'editable':True,'consumer_verified':True,'french_drafts':66,'natural_battle_verified':False};f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for name,out in [('alpha18_opening_final','apercu_intro_fr.png'),('alpha18_combat_loot_fixed','apercu_nom_variable_fr.png'),('alpha18_combat_loot_blue','apercu_nom_large_fr.png')]:shutil.copyfile(Path('work/emulation')/name/('frame03100.png' if 'opening' in name else 'frame24000.png'),r/out)
shutil.copyfile('work/status_messages_research_alpha17.json',r/'recherche_messages_etat.json')
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha17','alpha18').replace('apercu_suite_courte_fr.png','apercu_nom_variable_fr.png').replace('apercu_apothicaire_fr.png','apercu_nom_large_fr.png') for f in old];
if 'recherche_messages_etat.json' not in files:files.append('recherche_messages_etat.json')
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha18')
print('Packaged',archive.stat().st_size)

