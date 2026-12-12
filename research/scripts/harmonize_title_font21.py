from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/thg_title.py');s=p.read_text(encoding='utf-8');s=s.replace("        if identifier not in by_id:\n            continue\n        if by_id[identifier]['french'] == english:\n            continue\n        points, _ = layout(rom, by_id[identifier]['french'])", "        text = by_id[identifier]['french'] if identifier in by_id else english\n        points, _ = layout(rom, text)")
s=s.replace('Un texte identique à sa source conserve ses pixels originaux.', 'Les deux choix sont dessinés avec la même police, même si un seul texte est retouché.')
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'))
for row in v['assets']:
 if row['family']=='title_graphics':row['note']='Une ligne de96 pixels maximum. Les deux choix utilisent la même police, hauteur et ombre ; les libellés restent NOUVEAU JEU et CONTINUE. Le curseur et les crédits restent intacts.'
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
