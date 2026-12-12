"""Explicit draft terminology and reviewed literal rules for technical item text.
Unmatched strings stay English. Existing French edits are never overwritten.
"""
import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_codec as c
import thg_project as tool

path=Path('outputs/treasure_hunter_fr/projet_fr.json')
project=json.loads(path.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
names={0:'Sac à dos',81:'Mini-potion',82:'Potion',83:'Super-potion',84:"Miel d'abeille",85:'Potion de réveil',
86:'Sédatif',87:'Remède universel',88:'Fortifiant',89:'Potion SP',90:'Super-potion SP',91:'Friandise',
92:'Friandise fine',93:'Délice',94:'Graine de lapin',95:'Graine de casque',96:"Graine d'épée",97:'Graine de vie',
98:"Graine d'esquive",99:'Graine dorsale',100:'Graine explosive',101:'Gr. de vélocité',102:'Orbe fétide',
103:'Orbe toxique',104:'Orbe soporifique',105:"Orbe d'illusion",106:'Orbe mirage',107:'Orbe puanteur',108:'Orbe de soin',
109:'Croc de rat',110:'Croc de chat',111:'Croc de chien',112:'Croc de momie',113:"Urne d'exil",114:'Urne de glace',
115:'Urne de foudre',116:'Urne explosive',117:'Poupée souriante',118:'Poupée meurtrie',119:'Grenouille',
120:'Gren. sommeil',121:'Gren. fière',122:'Gren. musclée',123:'Gren. aplatie',125:'Potion extrême',126:'Gren. géante',
127:'Carnet de voyage',128:'Violon',129:'Clé',130:'Cristal Goganba',131:'Carte Chatren',133:'Orbe sombre',
134:'Œil de pyramide',135:'Pierre de voix',137:'Tablette pierre'}

literal={
"Can't get rid of that!":'Impossible à jeter.',
'Heals poison or HP+10':'Soigne le poison ou rend 10 PV',
'Heals sleep & delusion or HP+10':'Soigne sommeil/illusion ou PV +10',
'Heals confusion or HP+10':'Soigne la confusion ou rend 10 PV',
'Heals most ailments or HP+10':'Soigne les altérations ou PV +10',
'Raises strength':'Une résistance au hasard +1',
'Heals severe injuries':"Remède trop puissant pour l'homme",
'Green colored living animal':'Grenouille verte bien vivante',
'A huge, oily, green colored frog':'Grenouille géante au corps huileux',
'Detonates on contact. Do not eat.':'Explose au contact. Ne pas manger.',
'Protects against poison':'Protège du poison',
'Gradually recovers HP':'Rend progressivement des PV',
'Protects against many ailments':'Protège de nombreuses altérations',
'Protects from sleep':'Protège du sommeil',
'May inflict poison to enemies':'Peut empoisonner les ennemis',
'Protects against delusion':"Protège de l'illusion",
'Very stimulating!':'Très stimulant !',
'Max ACT+5. Stinks badly!':'PA max. +5. Une vraie puanteur !',
"It's useless":'Elle ne sert plus à rien.',
'Nearby people get teleported':'Téléporte les personnes proches',
'1-count to an ice storm':'Tempête de glace après 1 temps',
'2-count to a lightning storm':'Tempête de foudre après 2 temps',
'3-count to an explosion':'Explosion après 3 temps',
'Inflicts previous received damages':'Renvoie les derniers dégâts subis',
'Confuses enemy target':'Rend la cible confuse',
'Poisons enemy target':'Empoisonne la cible',
'Puts enemy target to sleep':'Endort la cible',
'Puts enemy to sleep':'Endort un ennemi',
'Dazes enemy target':'Inflige Illusion à la cible',
'Dazes target & area':'Inflige Illusion dans une zone',
'Confuses target & area':'Rend les cibles de la zone confuses',
'Fully restores HP to nearby people':'Rend tous les PV aux gens proches',
'Strengthens nearby people':'Renforce les personnes proches',
'Depresses nearby people':'Affaiblit les personnes proches',
"Brown G's adventure notes":"Notes d'aventure de Brown G",
'Holds important items':'Contient les objets importants',
"Key to Dr. Hello's house":'Clé de la maison du Dr Hello',
'Nice musical instrument':'Un bel instrument de musique',
}
stat={'ATT':'ATQ','DEF':'DEF','ACT':'PA','HP':'PV','SP':'SP','F-DEF':'DEF av.','B-DEF':'DEF ar.','Speed':'VIT','Evade':'Esquive','Mag':'MAG'}
def technical(source):
 s=source.strip()
 if s in literal:return literal[s]
 m=re.fullmatch(r'Recovers (\d+) (HP|SP)',s)
 if m:return f'Rend {m[1]} {stat[m[2]]}'
 m=re.fullmatch(r'Give to ally or ATT=(\d+) on enemy',s)
 if m:return f'Allié : donner / Ennemi : ATQ {m[1]}'
 m=re.fullmatch(r'(HP|SP)\+(\d+) or ATT=(\d+) on enemy',s)
 if m:return f'Allié : {stat[m[1]]} +{m[2]} / Ennemi : ATQ {m[3]}'
 m=re.fullmatch(r'Recovers HP or ATT=(\d+) on enemy',s)
 if m:return f'Allié : soin PV / Ennemi : ATQ {m[1]}'
 m=re.fullmatch(r"Ally's (Max )?(ACT|HP|F-DEF|B-DEF|ATT|Evade|Speed)\+(\d+) or ATT=(\d+) on enemy",s)
 if m:return f'{stat[m[2]]}{" max." if m[1] else ""} +{m[3]} / Ennemi : ATQ {m[4]}'
 m=re.fullmatch(r'Give to ally or (Sleep|Poison|Confusion) on enemy',s)
 if m:return 'Allié : donner / Ennemi : '+{'Sleep':'sommeil','Poison':'poison','Confusion':'confusion'}[m[1]]
 m=re.fullmatch(r'Give to ally or (Delusion|Confuse) (on enemy|targets)',s)
 if m:return 'Allié : donner / Zone : '+{'Delusion':'Illusion','Confuse':'confusion'}[m[1]]
 if s=='Give to ally or damage enemy':return 'Allié : donner / Ennemi : dégâts'
 m=re.fullmatch(r'HP\+(\d+) for (<F8:0C[0-9A-F]{2}>), HP\+(\d+) for others',s)
 if m:return f'{m[2]} : PV +{m[1]} / Autres : PV +{m[3]}'
 m=re.fullmatch(r"Wearer's (ATT|DEF)\+(\d+)",s)
 if m:return f'{stat[m[1]]} du porteur +{m[2]}'
 m=re.fullmatch(r'(Max )?(ACT|HP|F-DEF|B-DEF|ATT|DEF|Evade|Speed)\+(\d+)',s)
 if m:return f'{stat[m[2]]}{" max." if m[1] else ""} +{m[3]}'
 m=re.fullmatch(r'DEF\+(\d+) & protects from (lightning|fire|elementals)',s)
 if m:return f'DEF +{m[1]}, protection '+{'lightning':'foudre','fire':'feu','elementals':'élémentaire'}[m[2]]
 m=re.fullmatch(r'DEF\+(\d+), may put enemy to sleep',s)
 if m:return f'DEF +{m[1]}, peut endormir un ennemi'
 m=re.fullmatch(r'DEF\+(\d+) & fire punch attack',s)
 if m:return f'DEF +{m[1]}, coup de poing enflammé'
 m=re.fullmatch(r'DEF\+(\d+), beautiful decoration',s)
 if m:return f'DEF +{m[1]}, belle décoration'
 m=re.fullmatch(r'Attacks an enemy (3 times|once),? ATT=(\d+)',s)
 if m:return f'Attaque {"3" if m[1]=="3 times" else "1"} fois un ennemi : ATQ {m[2]}'
 # Ordinary equipment numeric summaries; transformations are deliberately literal.
 if s.startswith('ATT+'):
  s=s.replace('ATT+','ATQ +').replace('Crit+','Crit. +').replace('Mag+','MAG +')
  s=s.replace(' & Fire attack',', attaque de feu').replace(' & Ice attack',', attaque de glace').replace(' & Bolt attack',', attaque de foudre')
  s=s.replace(' & Delusion',', Illusion').replace(' & Fire Attack',', attaque de feu').replace(' & Bolt Attack',', attaque de foudre')
  s=s.replace('attacks twice','2 attaques').replace('hits front and back','frappe devant et derrière')
  s=s.replace('hits 3 spaces far','portée de 3 cases').replace('unlucky','porte malheur').replace("it's bent",'arme tordue')
  s=re.sub(r'knocks back (\d+)',r'recul de \1',s)
  return s
 return None

changed=[];unmatched=[];too_wide=[]
for row in project['assets']:
 if row['family']!='inventory' or row['french'] or not row.get('active',True):continue
 # Keep an explicit untranslated shared alias for the regression/diagnostic fixture.
 if row['id']=='I081.battle_use':continue
 if row['kind']=='name':translation=names.get(row['record_id'])
 else:translation=technical(row['english'])
 if translation is None:
  unmatched.append((row['id'],row['english']));continue
 test=dict(row,french=translation)
 try:tool.validate_asset(test,rom,font)
 except ValueError as exc:
  too_wide.append((row['id'],translation,str(exc)));continue
 row.update(french=translation,status='draft')
 row['note']+=' Brouillon FR. Valeurs et effets repris du texte anglais ; japonais consulté lorsqu’il est lisible. Contrôle en situation et relecture encore nécessaires.'
 if row['record_id']==88:row['note']+=' Correction de strength : le japonais indique une résistance au hasard +1.'
 if row['record_id']==125:row['note']+=' Correction de la description depuis le japonais : trop puissant pour un humain.'
 changed.append(row['id'])
path.write_text(json.dumps(project,ensure_ascii=False,indent=2),encoding='utf-8')
Path('work/inventory_translation_pending.json').write_text(json.dumps(dict(unmatched=unmatched,layout=too_wide),ensure_ascii=False,indent=2),encoding='utf-8')
print('Added drafts',len(changed),'unmatched',len(unmatched),'layout pending',len(too_wide))
for row in too_wide:print(*row)
