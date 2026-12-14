"""Empaqueteur alpha31 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha31.zip depuis les sources courantes :
copie du candidat prouvé nativement (SHA 8b50ac64..., frame 53500, 0 échec),
mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques),
rapport de portée, manifeste SHA256, ZIP, puis contrôle complet : extraction
dans un dossier propre, empreintes, reconstruction IPS/ROM à l'octet près.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
Les rapports antérieurs conservent leur portée initiale.
"""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,zipfile

PROVEN_ROM='8b50ac64955ad2e47e05d5965381ce7aa8a43ddb5537829c5d10557d280a8078'
r=Path('outputs/treasure_hunter_fr')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
h=sha('work/treasure_hunter_fr_alpha31.sfc')
assert h==PROVEN_ROM, f'ROM reconstruite != candidat prouvé nativement : {h}'
a=r/'Atelier_Treasure_Hunter_FR_alpha31.zip'
folder=Path('work/package_check_alpha31')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'
proof=json.loads(Path('research/reports/hud_labels_semantics32.json').read_text(encoding='utf-8'))
assert proof['sources']['built_sha256']==h

# 1. Artefacts de build et preuve native dans le dossier client.
for ext in ['ips','build.json']:
    shutil.copy2(f'work/treasure_hunter_fr_alpha31.{ext}',r/f'treasure_hunter_fr_alpha31.{ext}')
shutil.copy2('research/reports/hud_labels_semantics32.json',r/'verification_panneau_statut31.json')
shutil.copy2('research/reports/hud_labels_semantics32_native.png',r/'apercu_panneau_statut_fr.png')

# 2. Liste : manifeste alpha30 renommé + nouveautés alpha31.
files=[n.replace('alpha30','alpha31') if n in ('treasure_hunter_fr_alpha30.ips','treasure_hunter_fr_alpha30.build.json','verification_portee_alpha30.json') else n for n in json.loads((r/'manifest_files.json').read_text(encoding='utf-8'))]
for n in ['thg_hud_status.py','GLOSSAIRE.md','verification_panneau_statut31.json','apercu_panneau_statut_fr.png']:
    if n not in files:files.append(n)

# 3. État du projet.
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.31',date_client='2026-12-14',built_rom_sha256=h,total_french_drafts=3575)
d['unextracted_categories']=['Other bitmap/HUD labels and text engines beyond the status panel; exhaustive coverage unproven']
d['hud_status']={'fields':10,'labels':['NIV','PV','SP','ATTAQUE','VITESSE','GARDE AV','CRITIQUE','GARDE AR','ESQUIVE','FAIBLE'],'unchanged_labels':['ACT','EXP'],'semantics_validated_on_japanese':True,'native_verified':{'frame':53500,'tile_matches':'31/31','failures':0},'alpha30_regression':'byte-identical with HUD fields cleared and nine pre-correction strings restored','glossary':'GLOSSAIRE.md','all_contexts_verified':False}
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# 4. LIRE_MOI : en-tête, compteur, catégorie, fichiers, section alpha31.
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8')
s=s.replace('ALPHA 0.30','ALPHA 0.31',1)
s=s.replace('État du 13 décembre 2026.','État du 14 décembre 2026.',1)
s=s.replace('3 565 champs','3 575 champs',1)
s=s.replace('- Messages de combat : 69 textes séparés des noms du bestiaire.\n','- Messages de combat : 69 textes séparés des noms du bestiaire.\n- HUD / panneau de statut : 10 libellés (NIV, PV, SP, ATTAQUE, VITESSE,\n  GARDE AV, CRITIQUE, GARDE AR, ESQUIVE, FAIBLE), sémantique validée sur le\n  japonais. ACT et EXP restent inchangés.\n',1)
s=s.replace('thg_graphics.py / thg_title.py / thg_credits.py / thg_places.py / thg_lz.py : ressources graphiques éditables.\n','thg_graphics.py / thg_title.py / thg_credits.py / thg_places.py / thg_lz.py : ressources graphiques éditables.\nthg_hud_status.py : libellés du panneau de statut (H000..H009).\nGLOSSAIRE.md : termes validés et preuves (SP, FAIBLE, GARDE AV/AR).\n',1)
s=s.replace('treasure_hunter_fr_alpha30.ips : patch de cette version de travail.','treasure_hunter_fr_alpha31.ips : patch de cette version de travail.',1)
s+='\nALPHA 0.31 — PANNEAU DE STATUT\nDix libellés H000 à H009 dans la catégorie HUD / panneau de statut : NIV, PV, SP,\nATTAQUE, VITESSE, GARDE AV, CRITIQUE, GARDE AR, ESQUIVE et FAIBLE. ACT et EXP\nrestent inchangés. Mots entiers, capitales sans accents (8 px), deux-points\nretirés ; chaque libellé est peint dans ses cellules sans toucher aux valeurs.\nLe japonais valide la sémantique : SP est la ressource propre au jeu (pas PM),\nFAIBLE traduit 弱点, GARDE AV/GARDE AR traduisent Fガード/Bガード ; les\ntutoriels et graines associés sont harmonisés (GLOSSAIRE.md).\nPreuve native à la frame 53500 : 0 échec ; vider ces champs reconstruit\nalpha30 à l’octet près. Les autres libellés graphiques, tous les contextes du\npanneau et le jeu complet restent à traiter.\n'
p.write_text(s,encoding='utf-8')

# 5. Notes techniques.
p=r/'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8')+'\nAlpha31 : thg_hud_status.py ajoute H000..H009, catégorie HUD / panneau de statut.\nPanneau : page0 PC2F8020, page1 PC2F89BE intacte, carte PC2F9BB2 lignes 31..36 ;\ncapacités 2462/2656/1585, carte compressée actuelle 1561 (marge 24 octets).\nSP tuile 0x13B ; FAIBLE tuiles libres page0 0x19E/0x19F/0x1B0 (21px/24).\nDeux-points 0x148 et chiffres 0x50..0x59 intacts ; mots de carte avec 0x2000.\napply() peint tout libellé ayant un texte français, même identique à l\'anglais\n(cas SP) : ne pas réintroduire un saut sur égalité de texte.\nPreuve native frame53500 (hud_sp_faible_r2_53500_dump) : 31/31 tuiles, 0 échec.\nRégression : champs HUD vidés + neuf chaînes pré-correction = alpha30 à l\'octet\nprès. Glossaire client : GLOSSAIRE.md.\n',encoding='utf-8')

# 6. Portée des rapports : scan profond des empreintes SHA256 (le rapport HUD
# les niche sous sources), candidat == courant, sinon historique.
scope={'version':'alpha31','candidate_sha256':h,'current_reports':{},'historical_or_prior_candidate_reports':{},'note':'Un rapport est courant si une de ses empreintes SHA256, à quelque niveau que ce soit, égale le candidat ; sinon il est historique. verification_editeur.json est générique et toujours courant.','limits':['Status-panel labels proven natively at frame 53500 only; other party members, long values, level-ups, status ailments and weakness markers untested','No real CONTINUE load or full battle flow with the corrected labels verified','Other bitmap/HUD labels and text engines beyond the status panel remain unproven','No exhaustive dynamic consumers or full-game playthrough verified']}
def sha_fields(node,prefix=''):
    out={}
    if isinstance(node,dict):
        for k,v in node.items():
            key=f'{prefix}{k}'
            if isinstance(v,str) and 'sha256' in k:out[key]=v
            else:out.update(sha_fields(v,key+'.'))
    elif isinstance(node,list):
        for i,v in enumerate(node):out.update(sha_fields(v,f'{prefix}[{i}].'))
    return out
for n in files:
    if n.startswith('verification_') and n.endswith('.json') and n!='verification_portee_alpha31.json':
        ident=sha_fields(json.loads((r/n).read_text(encoding='utf-8')))
        key='current_reports' if h in ident.values() or n=='verification_editeur.json' else 'historical_or_prior_candidate_reports'
        scope[key][n]={'identification':ident,'scope':'Current source/candidate checks' if key=='current_reports' else 'Earlier evidence only; not rerun on alpha31'}
scope['current_reports']['verification_panneau_statut31.json']['packaged_from']='research/reports/hud_labels_semantics32.json'
(r/'verification_portee_alpha31.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# 7. Manifeste SHA256 puis ZIP (payload + manifeste).
m={n:sha(r/n) for n in files}
(r/'manifest_files.json').write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(a,'w',zipfile.ZIP_DEFLATED) as z:
    for n in files+['manifest_files.json']:z.write(r/n,n)

# 8. Contrôle complet : extraction propre, empreintes, reconstruction octet près.
with zipfile.ZipFile(a) as z:
    assert set(z.namelist())==set(m)|{'manifest_files.json'}
    assert not any(Path(n).suffix.lower() in ('.sfc','.smc','.rom','.srm','.sav','.state','.exe','.ttf','.otf') for n in z.namelist())
    z.extractall(folder)
assert all(sha(folder/n)==v for n,v in m.items())
subprocess.run([sys.executable,'-X','utf8',str(folder/'thg_project.py'),'build','work/roms/en.sfc',str(folder/'projet_fr.json'),'work/package_alpha31_rebuilt.ips','--rom-output','work/package_alpha31_rebuilt.sfc'],check=True,stdout=subprocess.DEVNULL)
assert Path('work/package_alpha31_rebuilt.ips').read_bytes()==(r/'treasure_hunter_fr_alpha31.ips').read_bytes()
assert sha('work/package_alpha31_rebuilt.sfc')==h

# 9. Rapport de paquet (écrit après le ZIP : il contient son empreinte).
q={'version':'alpha31','payload_files':len(m),'checks':['All extracted SHA256 hashes match','No ROM/save/emulator in archive','Extracted toolkit reproduces published IPS and tested ROM byte-for-byte'],'zip_sha256':sha(a),'built_rom_sha256':h,'limits':'Reproducible incomplete alpha; status-panel HUD added on top of alpha30; not full translation certification'}
(r/'verification_paquet_alpha31.json').write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
print('PASS alpha31 package',len(m),'payload files',a.stat().st_size,'bytes',h)