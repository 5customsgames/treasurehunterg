from pathlib import Path
import hashlib,json,shutil,zipfile,subprocess,sys
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();h=sha(Path('work/treasure_hunter_fr_alpha29_candidate.sfc'))
assert h=='d2f50ab89c2cdd9b9593fbe308043367d70a0ec422c902f18a2c383da1340341'
archive=r/'Atelier_Treasure_Hunter_FR_alpha29.zip';assert not archive.exists()
files=[n.replace('alpha28','alpha29') for n in json.loads((r/'manifest_files.json').read_text(encoding='utf-8'))]
assert json.loads((r/'verification_construction.json').read_text(encoding='utf-8'))['built_sha256']==h
assert json.loads((r/'verification_bandeau_combat29.json').read_text(encoding='utf-8'))['candidate_sha256']==h
editor=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert len(editor['checks'])==57 and all(sha(r/n)==v for n,v in editor['files_sha256'].items())
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8');assert 'ALPHA 0.29' not in s
s=s.replace('ALPHA 0.28','ALPHA 0.29',1).replace('3 561 champs','3 562 champs').replace('Messages de combat : 68 textes','Messages de combat : 69 textes').replace('treasure_hunter_fr_alpha28.ips','treasure_hunter_fr_alpha29.ips')
s+='\nALPHA 0.29 — BANDEAU COMBAT !\nW000 dans Messages de combat remplace le grand BATTLE!! par COMBAT !.\nUne ligne de96 pixels maximum, capitales françaises et signes disponibles.\nLa police bitmap est fournie : aucune police Windows ni bibliothèque tierce\nn’est nécessaire pour utiliser l’atelier. Les capacités compressées sont\nvérifiées à l’export ; un libellé trop complexe peut nécessiter une retouche.\nUn champ vide ou BATTLE!! conserve exactement le graphisme original.\nLe premier combat, une retouche avec cédille et le retour vers l’inventaire\nont été contrôlés. Les autres types de rencontre restent à vérifier.\nALLIES, STATS, END TURN et d’autres chemins de texte restent à traiter.\nLes rapports historiques et actuels sont distingués dans\nverification_portee_alpha29.json. Le jeu reste incomplet et les textes sont\ndes brouillons à relire en contexte.\n'
p.write_text(s,encoding='utf-8')
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.29',built_rom_sha256=h,total_french_drafts=3562);d['battle_banner']={'fields':1,'editable':True,'text':'COMBAT !','width_pixels':90,'capacity_pixels':96,'palette_unchanged':True,'first_encounter_verified':True,'all_encounter_types_verified':False};d['unextracted_categories']=['ALLIES / STATS / END TURN bitmap labels and other text engines; exhaustive coverage unproven'];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'notes_techniques.txt';p.write_text(p.read_text(encoding='utf-8')+'\nAlpha29 : thg_battle_banner.py et battle_banner_font.json ajoutent W000.\nRessources2FF02A/2FF27A bornées592/114 octets, tuiles4bpp2304 octets et carte512.\nTuiles1..48 en ordre par ligne ; tuile0 et49..71 préservées. Carte limitée aux\nlignes3..6 et colonnes10..21. Palette et16 pointeurs du répertoire inchangés.\nCOMBAT ! fait90 pixels et compresse592+114 ; aucune extension mémoire/code.\nLa cédille bitmap se limite àY29 pour rester visible devant les acteurs testés.\nLes49 contrôles dédiés ne certifient pas tous les types de rencontre.\n',encoding='utf-8')
for ext in ['ips','build.json']:shutil.copy2(Path('work/treasure_hunter_fr_alpha29_candidate.'+ext),r/('treasure_hunter_fr_alpha29.'+ext))
for dest,run,frame in [('apercu_annonces_combat_fr.png','alpha29_banner_french','frame52500.png'),('apercu_conseils_combat_fr.png','alpha29_banner_full_battle','frame54800.png')]:shutil.copy2(Path('work/emulation')/run/frame,r/dest)
native=[]
for name in ['alpha29_banner_french','alpha29_banner_full_battle']:
 m=json.loads((Path('work/emulation')/name/'run_manifest.json').read_text());assert m['rom_sha256']==h and m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames'];native.append(dict(run=name,manifest=m))
(r/'verification_emulation.json').write_text(json.dumps({'version':'alpha29','base_build_sha256':h,'native_runs':native,'limitations':['First encounter and announcement/inventory/tutorial scenario only; no full playthrough.','Banner prototype ROM is byte-identical to current compiler output.','Separate accented isolated fixture is identified in banner report.','Transient animation differences in frame54800; terminal VRAM/OAM/palette equal alpha28 control.']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for n in ['thg_battle_banner.py','battle_banner_font.json','verification_bandeau_combat29.json']:
 if n not in files:files.append(n)
scope={'version':'alpha29','candidate_sha256':h,'current_reports':{},'historical_or_prior_candidate_reports':{},'limits':['Translation incomplete; all French text remains draft','Delta from alpha28 is restricted to banner graphics/map and checksum, independently checked','Other previews and native evidence retain their recorded version scope']}
for n in files:
 if n.startswith('verification_') and n.endswith('.json') and n!='verification_portee_alpha29.json':
  report=json.loads((r/n).read_text(encoding='utf-8'));identification={k:v for k,v in report.items() if 'sha256' in k and isinstance(v,str)}
  target='current_reports' if h in identification.values() or n=='verification_editeur.json' else 'historical_or_prior_candidate_reports'
  scope[target][n]={'identification':identification,'scope':'Current source/editor or native checks' if target=='current_reports' else 'Retained earlier evidence; original ROM/version scope only'}
(r/'verification_portee_alpha29.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
m={n:sha(r/n) for n in files};(r/'manifest_files.json').write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for n in files+['manifest_files.json']:z.write(r/n,n)
folder=Path('work/package_check_alpha29');assert not folder.exists()
with zipfile.ZipFile(archive) as z:
 assert set(z.namelist())==set(m)|{'manifest_files.json'}
 assert not any(Path(n).suffix.lower() in ('.sfc','.smc','.rom','.srm','.sav','.state','.ttf','.otf','.exe') for n in z.namelist())
 z.extractall(folder)
assert all(sha(folder/n)==v for n,v in m.items())
subprocess.run([sys.executable,'-X','utf8',str(folder/'thg_project.py'),'build','work/roms/en.sfc',str(folder/'projet_fr.json'),'work/package_alpha29_rebuilt.ips','--rom-output','work/package_alpha29_rebuilt.sfc'],check=True,stdout=subprocess.DEVNULL)
assert Path('work/package_alpha29_rebuilt.ips').read_bytes()==(r/'treasure_hunter_fr_alpha29.ips').read_bytes();assert sha(Path('work/package_alpha29_rebuilt.sfc'))==h
report={'version':'alpha29','payload_files':len(m),'checks':['All extracted payload SHA256 hashes match','No ROM/save/emulator/TrueType/OpenType font files in archive','Extracted toolkit reproduces published IPS and native-tested ROM byte-for-byte'],'zip_sha256':sha(archive),'built_rom_sha256':h,'limits':'Reproducible alpha, not full translation completion'}
(r/'verification_paquet_alpha29.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('PASS alpha29 package',len(m),'files',archive.stat().st_size,'bytes')
