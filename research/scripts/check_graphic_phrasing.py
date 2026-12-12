import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_graphics as g
r=Path('work/roms/en.sfc').read_bytes()
for load,save,progress in [('Choisir jeu','Choisir case','Sauvegarde'),('Charger jeu','Choisir case','En cours'),('Choisir jeu','Choisir case','En cours')]:
 rows=[{'id':f'G{i:03d}.message','french':text} for i,text in enumerate((load,save,progress))]
 try:print(load,save,progress,g.build(r,rows)[1])
 except ValueError as e:print(e)
