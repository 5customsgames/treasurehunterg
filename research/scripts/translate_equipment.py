"""French display names, with full names retained for the editorial glossary."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_codec as c
import thg_project as tool

path=Path('outputs/treasure_hunter_fr/projet_fr.json');project=json.loads(path.read_text(encoding='utf-8'))
rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
short={1:'Dague',2:'Frêle',3:'Courte',4:'Épée',5:'Longue',6:'Grande épée',7:'Mirage',8:'Lapin',9:'Rouillée',10:'De feu',11:'De glace',12:'Draconique',
13:'Hache',14:'De combat',15:'Précision +',16:'Draconique',17:'Supérieure',18:'Du parieur',
19:'Lance',20:'Bipointe',21:'Dragon-feu',22:'Précision +',23:'Supérieure',24:'Du parieur',25:'Tordue',
26:'Boomerang',27:'De glace',28:'De foudre',29:'De qualité',30:'Précision',31:'Précision +',
32:'Chakram',33:'Du vent',34:'De foudre',35:'Précision',36:'Précision +',
37:'De feu',38:'Bâton',39:'De glace',40:'Églantier',41:'Magique',
42:'Rigide',43:'De cuir',44:'De cuir',45:"D'anneaux",46:"D'écailles",47:'Dragon-feu',48:'Renforcée',49:'De plaques',50:'Pyjama sage',51:'Supérieure',52:'Magique',
53:'Gilet',54:'De qualité',55:'Dragon-feu',56:'Djellaba',57:'De mage',58:'Magique',59:'Supérieure',60:"D'écailles",
61:'Gantelets',62:'Dragon-feu',64:'Dragon-roc',65:'De luxe',66:'De qualité',
67:'Céleste',68:'Protecteur',69:"D'attaque",70:'De garde',71:'Polyvalent',72:'De réveil',73:'Infernal',74:'Réalité',
75:'Ordinaires',76:'De qualité',77:'Petits bonds',78:'De lapin',79:'À picots',80:'Puantes',124:'Écrasés'}
full={1:'Dague',2:'Épée frêle',3:'Épée courte',4:'Épée',5:'Épée longue',6:'Grande épée',7:"Épée d'illusion chantante",8:'Épée de lapin',9:'Dague rouillée',10:'Épée de feu',11:'Épée de glace',12:'Épée du dragon céleste',
13:'Hache',14:'Hache de combat',15:'Hache de haute précision',16:'Hache du dragon céleste',17:'Grande hache',18:'Hache du parieur',
19:'Lance',20:'Lance à deux pointes',21:'Lance du dragon de feu',22:'Lance de haute précision',23:'Grande lance',24:'Lance du parieur',25:'Lance tordue',
26:'Boomerang',27:'Boomerang de glace',28:'Boomerang de foudre',29:'Boomerang de qualité',30:'Boomerang de précision',31:'Boomerang de haute précision',
32:'Chakram',33:'Chakram du vent',34:'Chakram de foudre',35:'Chakram de précision',36:'Chakram de haute précision',
37:'Bâton de feu',38:'Bâton',39:'Bâton de glace',40:"Bâton d'églantier",41:'Bâton magique',
42:'Tenue rigide',43:'Tenue de cuir',44:'Armure de cuir',45:"Armure d'anneaux",46:"Armure d'écailles",47:'Armure du dragon de feu',48:'Armure renforcée',49:'Armure de plaques',50:'Tenue du dormeur sage',51:'Armure supérieure',52:'Armure magique',
53:'Gilet',54:'Gilet de qualité',55:'Gilet du dragon de feu',56:'Djellaba',57:'Djellaba de mage',58:'Djellaba magique',59:'Djellaba supérieure',60:"Djellaba d'écailles",
61:'Gantelets',62:'Gantelets du dragon de feu',64:'Gantelets du dragon de pierre',65:'Gantelets de luxe',66:'Gantelets de qualité',
67:'Anneau céleste',68:'Anneau protecteur',69:"Anneau d'attaque",70:'Anneau de garde',71:'Anneau polyvalent',72:'Anneau de réveil',73:'Anneau infernal',74:'Anneau de réalité',
75:'Bottes ordinaires',76:'Bottes de qualité',77:'Bottes à petits bonds',78:'Bottes de lapin',79:'Bottes à picots',80:'Bottes puantes',124:'Gantelets écrasés'}

layout_fixes={
'I012.description':'ATQ +29, Crit. +10, foudre',
'I020.description':'ATQ +6, Crit. +1, devant/derrière',
'I037.description':'ATQ +8, Crit. +1, MAG +3, feu',
'I039.description':'ATQ +7, Crit. +1, MAG +3, glace',
'I085.name':"Potion d'éveil",'I087.name':'Remède complet','I095.name':'Gr. de casque',
'I098.name':"Gr. d'esquive",'I100.name':'Gr. explosive','I104.name':'Orbe de torpeur',
'I117.name':'Poupée joyeuse','I127.name':'Carnet',
'I132.name':"Statuette d'or",'I136.name':'Plume Völund',
'I130.description':'Artefact : apaise la tempête',
'I131.description':'Artefact : réduit la gravité',
'I132.description':'Artefact : sortie de donjon',
'I133.description':'Artefact : dissipe la confusion',
'I134.description':'Artefact : neutralise la foudre',
'I135.description':'Artefact : cette pierre parle !',
'I136.description':'Artefact : permet de voler',
'I137.description':'Ancienne tablette gravée',
}
changes=[];pending=[]
for row in project['assets']:
 if row['family']!='inventory':continue
 translation=None
 if row['kind']=='name' and row['record_id'] in short:
  if row['french']:continue
  icon=row['english'].split('>')[0]+'>'
  translation=icon+short[row['record_id']]
  row['canonical_french']=full[row['record_id']]
 elif row['id'] in layout_fixes and not row['french']:
  translation=layout_fixes[row['id']]
 if translation is None:continue
 test=dict(row,french=translation)
 try:tool.validate_asset(test,rom,font)
 except ValueError as exc:pending.append((row['id'],translation,str(exc)));continue
 row.update(french=translation,status='draft');changes.append(row['id'])
 row['note']+=' Nom ou résumé FR de travail. Le nom complet du glossaire est séparé du libellé court affiché en jeu ; relecture en contexte à terminer.'
path.write_text(json.dumps(project,ensure_ascii=False,indent=2),encoding='utf-8')
print('Added',len(changes),'pending',pending)
