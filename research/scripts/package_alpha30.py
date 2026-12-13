from pathlib import Path
import hashlib,json,shutil,subprocess,sys,zipfile
r=Path('outputs/treasure_hunter_fr')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
h=sha(Path('work/treasure_hunter_fr_alpha30_candidate.sfc'))
a=r/'Atelier_Treasure_Hunter_FR_alpha30.zip'
assert not a.exists(), 'Do not rerun release mutations'
report=json.loads((r/'verification_commandes_combat30.json').read_text(encoding='utf-8'))
assert report['candidate_sha256']==h and report['count']==69
files=[n.replace('alpha29','alpha30') if n in ('treasure_hunter_fr_alpha29.ips','treasure_hunter_fr_alpha29.build.json','verification_portee_alpha29.json') else n for n in json.loads((r/'manifest_files.json').read_text(encoding='utf-8'))]
for n in ['verification_commandes_combat30.json','apercu_commandes_combat_fr.png']:
 if n not in files:files.append(n)
for ext in ['ips','build.json']:shutil.copy2('work/treasure_hunter_fr_alpha30_candidate.'+ext,r/('treasure_hunter_fr_alpha30.'+ext))
shutil.copy2('work/emulation/alpha30_compiled_return/frame53700.png',r/'apercu_commandes_combat_fr.png')
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.30',built_rom_sha256=h,total_french_drafts=3565)
d['menus'].update(extracted_entries=80,records=80,french_drafts=79)
d['unextracted_categories']=['Other bitmap/HUD labels and text engines; exhaustive coverage unproven']
d['battle_commands']={'fields':['U020.message','U021.message','U022.message'],'texts':['ALLIÉS','EXAMINER','FIN TOUR'],'checks':69,'all_dynamic_consumers_verified':False}
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.29','ALPHA 0.30',1).replace('3 562 champs','3 565 champs').replace('treasure_hunter_fr_alpha29.ips','treasure_hunter_fr_alpha30.ips').replace('ALLIES, STATS, END TURN et d’autres chemins de texte restent à traiter.','Les autres chemins de texte restent à traiter.')
s+='\nALPHA 0.30 — COMMANDES DE COMBAT\nMenus : U020 ALLIÉS (24px), U021 EXAMINER (32px), U022 FIN TOUR (32px).\nLe japonais vérifie le sens ; EXAMINER remplace STATS. Les trois champs sont\nretouchables indépendamment, avec contrôle de largeur à l’export. La police\nd’inventaire est reconstruite pour conserver ces commandes après sa fermeture.\n69 contrôles dédiés, 33 structurels et 61 éditeur ; premiers combats et certains\nmenus du monde seulement. Les autres consommateurs dynamiques des cases\ngraphiques, tous les types de combat et le jeu complet restent à vérifier.\nLes rapports historiques conservent leur portée initiale.\n'
p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';p.write_text(p.read_text(encoding='utf-8')+'\nAlpha30 : U020/U021/U022 dans thg_interface.py, catégorie Menus.\nFONT PC2F89BE / MAP PC2F9BB2 ; 2098/1547 octets compressés, capacités2656/1585.\nEXAMINER emploie0C/C7/C8/09 ; garder C6/D6 et carte0FB6 intacts.\nLes paires09/19 et0C/1C doivent être vides et sans référence statique source.\nconfig_stream filtre CONFIG_IDS|CUSTOM_IDS, jamais tous les COMPACT_IDS.\nLes variantes inventaire sont régénérées depuis la police normale modifiée.\n',encoding='utf-8')
scope={'version':'alpha30','candidate_sha256':h,'current_reports':{},'historical_or_prior_candidate_reports':{},'limits':report['limits']}
for n in files:
 if n.startswith('verification_') and n.endswith('.json') and n!='verification_portee_alpha30.json':
  q=json.loads((r/n).read_text(encoding='utf-8'));ident={k:v for k,v in q.items() if 'sha256' in k and isinstance(v,str)}
  key='current_reports' if h in ident.values() or n=='verification_editeur.json' else 'historical_or_prior_candidate_reports'
  scope[key][n]={'identification':ident,'scope':'Current source/candidate checks' if key=='current_reports' else 'Earlier evidence only; not rerun on alpha30'}
(r/'verification_portee_alpha30.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
m={n:sha(r/n) for n in files};(r/'manifest_files.json').write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(a,'w',zipfile.ZIP_DEFLATED) as z:
 for n in files+['manifest_files.json']:z.write(r/n,n)
folder=Path('work/package_check_alpha30');assert not folder.exists()
with zipfile.ZipFile(a) as z:
 assert set(z.namelist())==set(m)|{'manifest_files.json'}
 assert not any(Path(n).suffix.lower() in ('.sfc','.smc','.rom','.srm','.sav','.state','.exe','.ttf','.otf') for n in z.namelist())
 z.extractall(folder)
assert all(sha(folder/n)==v for n,v in m.items())
subprocess.run([sys.executable,'-X','utf8',str(folder/'thg_project.py'),'build','work/roms/en.sfc',str(folder/'projet_fr.json'),'work/package_alpha30_rebuilt.ips','--rom-output','work/package_alpha30_rebuilt.sfc'],check=True,stdout=subprocess.DEVNULL)
assert Path('work/package_alpha30_rebuilt.ips').read_bytes()==(r/'treasure_hunter_fr_alpha30.ips').read_bytes()
assert sha(Path('work/package_alpha30_rebuilt.sfc'))==h
q={'version':'alpha30','payload_files':len(m),'checks':['All extracted SHA256 hashes match','No ROM/save/emulator in archive','Extracted toolkit reproduces published IPS and tested ROM byte-for-byte'],'zip_sha256':sha(a),'built_rom_sha256':h,'limits':'Reproducible incomplete alpha; not full translation certification'}
(r/'verification_paquet_alpha30.json').write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
print('PASS alpha30 package',len(m),'payload files',a.stat().st_size,'bytes',h)
