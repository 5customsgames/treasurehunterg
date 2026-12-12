from pathlib import Path
s=Path('work/package_alpha17.py').read_text(encoding='utf-8-sig')
# Adapt packaging mechanics; write new release notes independently below.
s=s.replace('alpha17','alpha18').replace('==3390','==3456').replace('total_french_drafts=3390','total_french_drafts=3456')
a=s.index('tests=[]');b=s.index("f=r/'LIRE_MOI.txt'",a)
s=s[:a]+'''tests=[]
for name in ['alpha18_opening_final']:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['exit_code']==0 and m['rom_sha256']==sha(rom)
 tests.append({'run':name,'manifest':m,'frames_sha256':{str(n):sha(d/f'frame{n:05d}.png') for n in [3100,3600,9000]}})
report={'version':'alpha18','base_build_sha256':sha(rom),'tests':tests,'combat_evidence':json.loads(Path('work/combat_loot_fix_evidence.json').read_text(encoding='utf-8')),'limitations':'Combat window diagnostics suppress menu renderer and perturb menu/palette. All five loot texts fit; not natural combat/item acquisition/full gameplay validation.'}
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')
'''+s[b:]
a=s.index("f=r/'LIRE_MOI.txt'");b=s.index("f=r/'etat_projet.json'",a)
s=s[:a]+'''f=r/'LIRE_MOI.txt';t=f.read_text(encoding='utf-8').replace('ALPHA 0.17','ALPHA 0.18',1).replace('3 390 champs','3 456 champs').replace('alpha17.ips','alpha18.ips');t+='\\nALPHA 0.18\\n66 messages de combat traduits et éditables dans leur rubrique distincte.\\nNombres variables : largeur maximale prise en compte (3,5 ou8 chiffres).\\nMessages de butin à nom variable : flux séparé pour éviter un conflit de\\ntampon. Les cinq variantes ont été vues dans une fenêtre native isolée.\\nLe diagnostic perturbe les menus ; il ne valide pas un combat normal.\\n31 contrôles de construction et25 contrôles éditeur passent.\\n';f.write_text(t,encoding='utf-8')
f=r/'notes_techniques.txt';t=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.17','NOTES TECHNIQUES ALPHA 0.18',1);t+='\\nALPHA18 : table66 messages85:F565, lecteur82:C7E5. C035..39 utilisent\\nfar_stream car le parent dictionnaire avec F8:18 corrompt le tampon.\\nF8:04 modes0/1=8bits,2=16bits,3=24bits ; réserve3/5/8 chiffres.\\n';f.write_text(t,encoding='utf-8')
'''+s[b:]
s=s.replace("version='alpha 0.17'","version='alpha 0.18'")
s=s.replace("d['status_messages_research']={'records':66,'editable':False,'consumer_verified':False}","d['status_messages_research']={'records':66,'editable':True,'consumer_verified':True,'french_drafts':66,'natural_battle_verified':False}")
s=s.replace("('alpha18_f818_probe','apercu_nom_variable_fr.png'),('alpha18_f818_wide','apercu_nom_large_fr.png')","('alpha18_combat_loot_fixed','apercu_nom_variable_fr.png'),('alpha18_combat_loot_blue','apercu_nom_large_fr.png')")
s=s.replace("/name/'frame03100.png',r/out)","/name/('frame03100.png' if 'opening' in name else 'frame24000.png'),r/out)")
s=s.replace("f.replace('alpha16','alpha18')","f.replace('alpha17','alpha18')")
s=s.replace("files.append('recherche_messages_etat.json')","\nif 'recherche_messages_etat.json' not in files:files.append('recherche_messages_etat.json')")
Path('work/package_alpha18.py').write_text(s,encoding='utf-8')
