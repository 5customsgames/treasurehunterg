"""Empaqueteur alpha32 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha32.zip depuis les sources courantes :
la reconstruction canonique du pipeline (SHA d1178b68..., drapeau projet
bottom_bar_pv actif) dont le corps est identique à l'octet près au candidat
prouvé nativement (SHA c8a52327..., run bottom_bar_pv32_53500_dump, complet
53820, exit 0) hormis les 4 octets du champ checksum SNES (0x7fdc..0x7fdf)
recalculés par le pipeline — le candidat portait le champ obsolète d'alpha31.
Mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques ;
GLOSSAIRE.md déjà mis à jour), rapport de portée, manifeste SHA256, ZIP, puis
contrôle complet : extraction dans un dossier propre, empreintes,
reconstruction IPS/ROM à l'octet près depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
Les rapports antérieurs conservent leur portée initiale.
"""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,zipfile

BUILT='d1178b6859434b3f468b8f0210ab96ca52dab75837a5a61b251b6173fe6adf33'
CAND='c8a52327784a221346cd80674d9d24f822bc44dbaa29af596e12b6db4a47db49'
r=Path('outputs/treasure_hunter_fr')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée : reconstruction canonique, candidat prouvé, identité
#    du corps hormis le champ checksum, rapport d'audit r4, run natif, build.
h=sha('work/treasure_hunter_fr_alpha32.sfc')
assert h==BUILT, f'reconstruction pipeline != SHA canonique attendu : {h}'
assert sha('work/bottom_bar_pv32_candidate.sfc')==CAND, 'candidat prouvé nativement != SHA attendu'
a=Path('work/treasure_hunter_fr_alpha32.sfc').read_bytes()
b=Path('work/bottom_bar_pv32_candidate.sfc').read_bytes()
assert len(a)==len(b)==4194304, 'longueurs inattendues'
diff=[i for i in range(len(a)) if a[i]!=b[i]]
assert len(diff)==4 and all(0x7fdc<=i<0x7fe0 for i in diff), f'différences hors champ checksum : {[hex(i) for i in diff]}'
audit=json.loads(Path('research/reports/labels_hors_panneau_audit32.json').read_text(encoding='utf-8'))
assert audit['pv32_candidate']['preuve_native']['rom_sha256']==CAND, 'audit : preuve native pas sur le candidat'
assert audit['revision'].startswith('r4') and 'adopté en alpha32' in audit['pv32_candidate']['titre'], 'audit pas en r4 adopté'
run=json.loads(Path('work/emulation/bottom_bar_pv32_53500_dump/run_manifest.json').read_text(encoding='utf-8'))
assert run['rom_sha256']==CAND and run['exit_code']==0 and str(run['completed_frames'])=='53820', 'run natif incomplet'
assert Path('work/emulation/bottom_bar_pv32_53500_dump/complete.txt').read_text().strip()=='53820'
bj=json.loads(Path('work/treasure_hunter_fr_alpha32.build.json').read_text(encoding='utf-8'))
assert bj['bottom_bar_pv'] is True and bj['sha256']==BUILT, '.build.json incohérent'
assert json.loads((r/'projet_fr.json').read_text(encoding='utf-8'))['bottom_bar_pv'] is True, 'drapeau projet absent'
vc=json.loads((r/'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256']==BUILT and vc['patch_sha256']==sha('work/treasure_hunter_fr_alpha32.ips'), 'verification_construction incohérente'
a=r/'Atelier_Treasure_Hunter_FR_alpha32.zip'
folder=Path('work/package_check_alpha32')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'

# 1. Artefacts de build et preuve native dans le dossier client.
for ext in ['ips','build.json']:
    shutil.copy2(f'work/treasure_hunter_fr_alpha32.{ext}',r/f'treasure_hunter_fr_alpha32.{ext}')
shutil.copy2('research/reports/labels_hors_panneau_audit32.json',r/'verification_barre_actions32.json')
shutil.copy2('research/evidence/bottom_bar_pv32_53500_dump/frame53500.png',r/'apercu_barre_actions_pv.png')

# 2. Liste : manifeste alpha31 renommé + nouveautés alpha32.
files=[n.replace('alpha31','alpha32') if n in ('treasure_hunter_fr_alpha31.ips','treasure_hunter_fr_alpha31.build.json','verification_portee_alpha31.json') else n for n in json.loads((r/'manifest_files.json').read_text(encoding='utf-8'))]
for n in ['thg_bottom_bar.py','verification_barre_actions32.json','apercu_barre_actions_pv.png']:
    if n not in files:files.append(n)
assert len(files)==69 and len(set(files))==69, f'manifeste inattendu : {len(files)} entrées'

# 3. État du projet.
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.32',date_client='2026-12-14',built_rom_sha256=BUILT,total_french_drafts=3575)
d['unextracted_categories']=['Battle announcements N000/N001 have French drafts but their native pointers were never rewired (inherited from audit28)','Other bitmap/HUD labels and text engines beyond the status panel and bottom bar; exhaustive coverage unproven']
d['bottom_bar_pv']={'scope':'bottom action bar (exploration bar and portrait bar)','label':'PV replaces HP; ACT unchanged','method':'native tile copies in f0 only: t040:=P, t041:=V(0x1D6); tilemap untouched; status-panel font not used for the bottom bar','flag':'bottom_bar_pv in projet_fr.json; off + HUD fields => alpha31 byte-identical; off + HUD cleared => alpha30 byte-identical','native_verified':{'frame':53500,'run':'bottom_bar_pv32_53500_dump','exploration_bar':'PV 62/62 / ACT 8/8','portrait_bar':'PV 99 / PV 62','failures':0},'battle_bar':'inferred from demonstrated facts (same tiles, tilemap unchanged, runtime CHR==static in battle); not captured on the candidate','proper_names':'RED/BLUE kept pending the proper-name policy decision','glossary':'GLOSSAIRE.md','all_contexts_verified':False}
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# 4. LIRE_MOI : en-tête, fichiers, ips, section alpha32.
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8')
s=s.replace('ALPHA 0.31','ALPHA 0.32',1)
s=s.replace('thg_hud_status.py : libellés du panneau de statut (H000..H009).\n','thg_hud_status.py : libellés du panneau de statut (H000..H009).\nthg_bottom_bar.py : repassage de la barre d\'action du bas (« PV »).\n',1)
s=s.replace('treasure_hunter_fr_alpha31.ips : patch de cette version de travail.','treasure_hunter_fr_alpha32.ips : patch de cette version de travail.',1)
s+='\nALPHA 0.32 — BARRE D\'ACTION DU BAS « PV »\nLa barre d\'action du bas affiche désormais « PV » au lieu de « HP », sur la\nbarre d\'exploration et sur la barre de portraits ; « ACT » reste inchangé.\nMéthode : copie de tuiles natives dans la police page0 (t040 := P, t041 := V\nemprunté à la tuile libre 0x1D6), carte d\'écrans intacte — la police épaisse\nd\'origine est conservée, aucune nouvelle police n\'est ajoutée. Le repassage\nest contrôlé par le drapeau projet bottom_bar_pv (module thg_bottom_bar.py) ;\ndésactivé, il restitue alpha31 à l\'octet près avec les champs HUD, et alpha30\nà l\'octet près avec les champs HUD vidés.\nPreuve native à la frame 53500 : barre d\'exploration « PV 62/62 », barre de\nportraits « PV 99 » / « PV 62 », panneau de statut resté en français ; le\nmoteur n\'écrase pas les tuiles repassées. La barre de bataille référence les\nmêmes tuiles mais n\'a pas été capturée sur ce candidat : inférence solide,\ncapture à faire. Les noms RED/BLUE attendent la décision sur les noms propres.\nLes annonces de bataille N000/N001 ont des brouillons français mais leurs\npointeurs natifs ne sont pas encore recâblés ; les autres libellés graphiques\net le jeu complet restent à traiter.\n'
p.write_text(s,encoding='utf-8')

# 5. Notes techniques.
p=r/'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8')+'\nAlpha32 : thg_bottom_bar.py — barre d\'action du bas « PV » intégrée au pipeline.\nDrapeau bottom_bar_pv dans projet_fr.json ; thg_interface.build ne touche f0\nque si hud ou le drapeau est actif. f0 : t040 (0x140) := copie de t041 (P),\nt041 (0x141) := copie de 0x1D6 (V non référencé en page0 EN) ; carte DF9BB2\nintacte ; police PATTERNS du panneau non utilisée pour la barre du bas.\nf0 recompressée 1841/2462. Preuve native frame53500 (bottom_bar_pv32_53500_dump,\ncomplet 53820, exit 0) : barre d\'exploration « PV 62/62 », barre de portraits\n« PV 99 »/« PV 62 », panneau intact ; CHR 0x140/0x141 non écrasées. Barre de\nbataille inférée, non capturée. Reconstruction canonique d1178b68 (checksum\n0A53 recalculé par le pipeline) ; candidat natif c8a52327 avec le champ\nchecksum obsolète d\'alpha31 (0C65) : 4 octets diffèrent en 0x7fdc..0x7fdf,\ncorps identiques, preuve native transposable. Régressions : drapeau éteint\n+ HUD = alpha31 à l\'octet près ; drapeau éteint + HUD vidés = alpha30 à\nl\'octet près. check_project.py : invariant checksum corrigé (sonde\nFF FF 00 00) + saut hud_status, 33/33 PASS. Glossaire client : GLOSSAIRE.md.\n',encoding='utf-8')

# 6. Portée des rapports : scan profond des empreintes SHA256 ; courant si une
# empreinte égale la reconstruction canonique OU le candidat prouvé nativement.
scope={'version':'alpha32','built_sha256':BUILT,'native_candidate_sha256':CAND,'current_reports':{},'historical_or_prior_candidate_reports':{},'note':'Un rapport est courant si une de ses empreintes SHA256, à quelque niveau que ce soit, égale la reconstruction canonique d1178b68… ou le candidat prouvé nativement c8a52327… ; sinon il est historique. verification_editeur.json est générique et toujours courant. Le candidat natif porte le champ checksum obsolète d\'alpha31 (0C65) : la reconstruction canonique d1178b68… ne diffère que de ces 4 octets (0x7fdc..0x7fdf, checksum recalculé par le pipeline) ; corps identiques, donc preuve native transposable (Mesen ignore ce champ).','limits':['Bottom bar « PV » proven natively at frames 53500/52900 on the candidate (exploration + portrait bars); battle bottom bar inferred, not captured on the candidate','Other bitmap/HUD labels and text engines beyond the status panel and bottom bar remain unproven','Battle announcements N000/N001 French drafts exist but native pointers are not rewired','Proper-name policy for RED/BLUE pending','No exhaustive dynamic consumers or full-game playthrough verified','No real CONTINUE load or full battle flow with the bottom bar verified']}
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
    if n.startswith('verification_') and n.endswith('.json') and n!='verification_portee_alpha32.json':
        ident=sha_fields(json.loads((r/n).read_text(encoding='utf-8')))
        key='current_reports' if ({BUILT,CAND}&set(ident.values())) or n=='verification_editeur.json' else 'historical_or_prior_candidate_reports'
        scope[key][n]={'identification':ident,'scope':'Current source/candidate checks' if key=='current_reports' else 'Earlier evidence only; not rerun on alpha32'}
scope['current_reports']['verification_barre_actions32.json']['packaged_from']='research/reports/labels_hors_panneau_audit32.json'
(r/'verification_portee_alpha32.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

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
subprocess.run([sys.executable,'-X','utf8',str(folder/'thg_project.py'),'build','work/roms/en.sfc',str(folder/'projet_fr.json'),'work/package_alpha32_rebuilt.ips','--rom-output','work/package_alpha32_rebuilt.sfc'],check=True,stdout=subprocess.DEVNULL)
assert Path('work/package_alpha32_rebuilt.ips').read_bytes()==(r/'treasure_hunter_fr_alpha32.ips').read_bytes()
assert sha('work/package_alpha32_rebuilt.sfc')==BUILT

# 9. Rapport de paquet (écrit après le ZIP : il contient son empreinte).
q={'version':'alpha32','payload_files':len(m),'checks':['All extracted SHA256 hashes match','No ROM/save/emulator in archive','Extracted toolkit reproduces published IPS and canonical ROM byte-for-byte','Canonical rebuild differs from the natively-proven candidate only in the 4 SNES checksum bytes at 0x7fdc..0x7fdf'],'zip_sha256':sha(a),'built_rom_sha256':BUILT,'native_candidate_sha256':CAND,'limits':'Reproducible incomplete alpha; bottom-bar « PV » added on top of alpha31 via the bottom_bar_pv flag; battle bar inferred not captured; not full translation certification'}
(r/'verification_paquet_alpha32.json').write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
print('PASS alpha32 package',len(m),'payload files',a.stat().st_size,'bytes',BUILT)
