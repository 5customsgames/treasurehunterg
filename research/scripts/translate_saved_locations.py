from pathlib import Path
import json
r=Path('outputs/treasure_hunter_fr');p=r/'thg_places.py';s=p.read_text(encoding='utf-8').replace("'巨人の塔'","'魔人の塔'");p.write_text(s,encoding='utf-8')
drafts=[
("Grotte\nd'Iraato","Grotte d’Iraato"),("Sebia","Sebia"),("Foret\nd'Iraato","Forêt d’Iraato"),("Tania","Tania"),
("Gorgo-\nbina","Gorgobina"),("Abnoba\nPied O.","Piémont ouest d’Abnoba"),("Tour du\nDemon","Tour du Démon"),("Flanc\nd'Abnoba","Flanc d’Abnoba"),
("Grotte\nd'Herman","Grotte d’Herman"),("Chateau\nNekobaba","Château de Nekobaba"),("Ile des\nKoropok.","Île des Koropokkuru"),("Port\nd'Akrass","Port d’Akrass"),
("Tour de\nBabel","Tour de Babel"),("Souter.\nde Haro","Souterrain de Haro"),("Village\nPyramide","Village de la Pyramide"),("Petite\npyramide","Petite Pyramide"),
("Grande\npyramide","Grande Pyramide"),("Ravi","Ravi"),("Unoi","Unoi"),("Rekur","Rekur"),
("Ville\nsouter.","Ville souterraine"),("Atlantis","Atlantis"),("Machine\nmemoire","Machine d’enregistrement"),("Pays de\nl'Arbre","Pays de l’Arbre-Monde"),
("Chateau\nArbre-M.","Château de l’Arbre-Monde"),("Ecole de\nFalua","École de Falua"),("Foret de\nDahara","Forêt de Dahara"),("Chateau\nd'Aroshu","Château d’Aroshu")]
Path('work/save_location_french_drafts.json').write_text(json.dumps(drafts,ensure_ascii=False,indent=2),encoding='utf-8')
p=r/'projet_fr.json';v=json.loads(p.read_text(encoding='utf-8'))
for row in v['assets']:
 if row['family']=='place_labels':
  text,full=drafts[row['record_id']];row.update(french=text,canonical_french=full,status='draft')
  if row['record_id']==6:row['japanese']='魔人の塔';row['note']+=' Nom 魔人の塔 également attesté par le libellé japonais du script à2472D7 ; lecture du petit glyphe graphique seule ambiguë.'
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
