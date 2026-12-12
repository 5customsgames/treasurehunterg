import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
next(x for x in project['entries'] if x['id']=='D0A31D5')['french']='Bravo à tous les deux !\nVoici <F8:1660>\npour <F8:0C00>.'
texts=['','Pas assez de SP.','Aucune épée équipée.',"L'ennemi est hors de portée.",'Le passage est bloqué devant.','Niveau maximum atteint.','<F8:14> ne peut plus rien porter.','Personne devant pour recevoir.',"C'est <F8:12>.",'Un obstacle ne peut rien recevoir.','Ne jetez pas cet objet.','Confusion.','Aucun trouble à soigner.','Sort hors de portée.','Les PV sont déjà au maximum.','<F8:14> : PA déjà au maximum.','<F8:14> a perdu connaissance.','Plus de place pour en poser.','Aucun ennemi à proximité.','Aucun ennemi en face.','À jouer par <F8:0C03> seulement.',"Ce n'est pas le moment.","Inutilisable pour l'instant.",'Il suffit de le porter sur soi.','Aucune confusion à soigner.',"<F8:0E> ne peut pas l'utiliser.","Ça brûle trop pour l'utiliser.",'Ce serait du gaspillage.','Ça piquerait trop à manger.','Gérez votre groupe ici.']
assert len(texts)==30
for row in project['assets']:
 if row['family']=='menu_messages' and row['record_id']:
  row.update(french=texts[row['record_id']],status='draft');p.validate_asset(row,rom,font)
  row['note']+=' Brouillon confronté au japonais par pointeur de table.' if row['japanese'] else ' Aide du groupe observée par le lecteur natif ; source japonaise non alignée.'
  if row['record_id']==15:row['note']+=' JP : ACT, donc PA ; la version anglaise a écrit attack.'
  if row['record_id']==17:row['note']+=' JP : impossible de poser davantage ; contact en anglais était un contresens.'
  if row['record_id']==20:row['note']+=' JP : seul ce personnage peut jouer de l’instrument.'
  if row['record_id']==12:row['note']+=' JP : aucune dégradation de l’état à soigner.'
 if row['id']=='B069.name':row['note']+=' Source JP dynamique : 10 F8 0C 00 FF, insertion du nom du héros. Le J-Elf anglais reste intact en attente d’identification en combat.'
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'dialog_categories.json';d=json.loads(f.read_text(encoding='utf-8'))
for ident in ['D0A3044','D0A30C0','D0A30F8','D0A311E','D0A3125','D0A323A','D0A325F','D0A32A3','D0A32E1','D0A3300','D0A330E','D0A4185','D0A41C0','D0A41C7','D0A3D25']:d['categories'][ident]='tutorials'
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('29 messages de menu traduits ;',len(d['categories']),'répliques de tutoriel classées.')
