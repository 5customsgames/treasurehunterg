from pathlib import Path
import hashlib,json,shutil,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha22_candidate.sfc');h=sha(rom)
for name in ['verification_construction.json','verification_graphismes.json','verification_lieux.json','verification_titre.json','verification_credits.json','verification_interface.json']:
 assert json.loads((r/name).read_text(encoding='utf-8'))['built_sha256']==h,name
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.22',built_rom_sha256=h,total_french_drafts=3500);d['menus'].update(extracted_entries=48,records=48,french_drafts=47);d['main_menu_graphics']=dict(fields=4,labels=['OBJETS','TALENTS','RÉGLER','QUITTER'],native_verified=True,all_menu_graphics_complete=False);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.21','ALPHA 0.22',1).replace('3 496 champs','3 500 champs').replace('treasure_hunter_fr_alpha21.ips','treasure_hunter_fr_alpha22.ips');s+='\nALPHA 0.22 — MENU PRINCIPAL\nOBJETS, TALENTS, RÉGLER et QUITTER remplacent les quatre commandes anglaises.\nCes quatre champs U000 à U003 se retouchent dans Menus / Messages.\nLeur police graphique accepte les capitales françaises accentuées.\nLa largeur et la taille compressée sont contrôlées avant export.\nContrôles natifs ciblés du menu et d’un inventaire alimenté pour le test ;\nles autres libellés système et le parcours complet restent à traiter.\n';p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';p.write_text(p.read_text(encoding='utf-8')+'\nAlpha22 : U000–U003, police 2bpp DF89BE et modèles DF9BB2.\nAllocations natives japonaises 2656/1585 octets, bornées par DF941E/DFA1E3.\nLes champs occupent uniquement leurs tuiles et références déclarées ;\nles deux références ITEM 0144/0444 sont actualisées ensemble.\nValidation native : alpha22_main_menu et alpha22_inventory, ressources et VRAM exactes.\n',encoding='utf-8')
for ext in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha22_candidate.'+ext),r/('treasure_hunter_fr_alpha22.'+ext))
shutil.copyfile('work/emulation/alpha22_main_menu/frame25200.png',r/'apercu_menu_fr.png')
shutil.copyfile('work/emulation/alpha22_credit_text_final/frame02400.png',r/'apercu_titre_fr.png')
runs=[]
for name in ['alpha22_main_menu','alpha22_inventory','alpha22_credit_text_final','alpha22_credit_text_up']:
 m=json.loads((Path('work/emulation')/name/'run_manifest.json').read_text());assert m['rom_sha256']==h and m['exit_code']==0;runs.append(dict(run=name,manifest=m))
(r/'verification_emulation.json').write_text(json.dumps(dict(version='alpha22',base_build_sha256=h,native_runs=runs,limitations=['Targeted title, menu and seeded inventory checks only.','Earlier play/save evidence retains its original version scope. Full game remains incomplete.']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
files=[n.replace('alpha21.','alpha22.') for n in json.loads((r/'manifest_files.json').read_text())]
for n in ['thg_interface.py','verification_interface.json','apercu_menu_fr.png']:
 if n not in files:files.append(n)
(r/'manifest_files.json').write_text(json.dumps({n:sha(r/n) for n in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha22.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for n in files+['manifest_files.json']:z.write(r/n,n)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha22')
print('Packaged',len(files),'payload files;',archive.stat().st_size,'bytes; ROM',h)
