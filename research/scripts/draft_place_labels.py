import json
from pathlib import Path
f=Path('work/place_labels_research_alpha19.json');v=json.loads(f.read_text(encoding='utf-8'));names=['Rouen','Sebia',"Forêt d’Iraato",'Tania','Forêt des Chats',"Grotte d’Iraato",'Mont Abnoba','Tour du Démon','Port de Gorgobina',"Port d’Akrass",'Ravi',"École de Falua",'Forêt derrière le château','Haama','Rekur','Unoi','Pyramide','Grande Pyramide',"Grotte d’Herman",'Rouen en flammes',"Château d’Aroshu",'Tour de Babel']
assert len(names)==len(v['entries'])
for e,t in zip(v['entries'],names):e.update(french_draft=t,status='research_draft',insertion_verified=False)
more=['Grotte souterraine',"Forêt d’Ara",'Forêt d’Ui',"Pied de l’Arbre-Monde","Pays de l’Arbre-Monde",'Colline de Piesura','Île des Koropokkuru','Grotte des Koropokkuru','Cité souterraine','Forêt de Zaza','Forêt de Muban','Forêt de Suko',"Forêt d’Herman",'Forêt de Noie','Forêt de Dahara',"Château d’Atlantis",'Canal souterrain','Passage souterrain de Haro',"Oiseau de fer vers l’Arbre-Monde",'Libération du cristal']
assert len(more)==len(v['jp_continuation_research'])
for e,t in zip(v['jp_continuation_research'],more):e.update(french_draft=t,status='research_draft',insertion_verified=False)
v['glyph_evidence']={'image':'work/place_labels_kanji.png','readings':{'37B':'都','37C':'市','111':'道','306':'路','192':'元','324':'港','28D':'学','3A0':'校'},'important':'地下都市 is underground city, not ruins; Gorgobina/Akrass ports; Falua school.'};f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
