import json,sys
from pathlib import Path
root=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(root.resolve()))
import thg_codec as c,thg_project as p
rows=[
('Heurt','Repousse la cible de 1 case.'),
('Double taille','Frappe deux fois de suite.'),
('Moulinet','Attaque en tournoyant.'),
('Percée','Transperce sur 4 cases.'),
('Grande percée','Transperce sur 8 cases.'),
]
rows+=rows[:1]*3
rows += [('Éjecteur','Projette celui qui marche dessus.'),('Piège mirage','Plonge la cible dans les illusions.'),('Mine de feu','Brûle celui qui marche dessus.'),('Piège fétide','Rend la cible confuse.'),('Piège sommeil','Endort celui qui marche dessus.')]
rows+=rows[8:9]*3
rows += [
('Étincelle','Feu sur la case juste devant soi.'),
('Flamme','Feu en ligne sur 3 cases devant soi.'),
('Brasier','Feu en ligne sur 5 cases devant soi.'),
('Soin','Rend 40 PV à soi ou un proche.'),
('Soin +','Rend 50 PV à un allié au choix.'),
('Soin général','Rend 60 PV à tous les alliés.'),
('Purification','Guérit soi ou un allié proche.'),
('Purification +','Guérit un allié au choix.'),
('Purif. groupe','Guérit tous les alliés.'),
('Élan','Hausse un peu les PA max. ciblés.'),
('Élan +','Augmente les PA max. de la cible.'),
('Élan général','PA max. du groupe : légère hausse.'),
('Drain','Vole les PV de l’ennemi devant soi.'),
('Drain +','Vole plus de PV à l’ennemi en face.'),
('Drain de zone','Vole les PV des ennemis proches.'),
('Givre','Glace sur la case juste devant soi.'),
('Glace','Glace en croix devant soi.'),
('Blizzard','Glace sur 3 croix devant soi.'),
('Foudre I','Foudre sur 4 cases autour de soi.'),
('Foudre II','Foudre sur 12 cases autour de soi.'),
('Foudre III','Foudre sur 24 cases autour de soi.'),
('Météore I','Météores sur 2 rangs autour de soi.'),
('Météore II','Météores sur 3 rangs autour de soi.'),
('Météore III','Météores sur 4 rangs autour de soi.'),
]
assert len(rows)==40
project=json.loads((root/'projet_fr.json').read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for row in project['assets']:
 if row['family']!='abilities':continue
 text=rows[row['record_id']][row['kind']=='description'].replace('’',"'")
 row.update(french=text,status='draft')
 if row['kind']=='name':row['canonical_french']='Purification générale' if row['record_id']==24 else text
 row['note']=row['note'].split(' Brouillon confronté')[0]+' Brouillon confronté au japonais : portée et effet conservés ; rendu en menu à valider.'
 try:p.validate_asset(row,rom,font)
 except ValueError as e:print(e);raise
(root/'projet_fr.json').write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('80 champs de compétences validés')

