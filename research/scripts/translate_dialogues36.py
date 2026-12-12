import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D190FE9':"On dirait une écriture",
'D190FF6':"ancienne.",
'D191001':"Le carnet indique encore cinq lieux.",
'D191016':"Grotte des Koropokkuru, cité souterraine, pyramide,",
'D191036':"Stonehenge et grotte de Kulha.",
'D191040':"La grotte des Koropokkuru... Serait-elle sur cette île ?",
'D191064':"La grotte des Koropokkuru... Y aurait-il un autre Oopart ici ?",
'D19108F':"Don du démon : <F8:1686>.",
'D1910A2':"Herman : cristal de Goganba. Île des Koropokkuru : spirale d'or.",
'D1910CD':"Quatre lieux encore. Ils sont sûrement liés",
'D1910F1':"aux énigmes résolues par Papa.",
'D1910FB':"Cité souterraine, pyramide, Kulha, Stonehenge.",
'D191118':"Quatre lieux à explorer.",
'D191132':"Le carnet parle bien de la pyramide, mais...",
'D19114C':"Peut-on vraiment y aller par la maison du Dr Hello ?",
'D191177':"Allons chez le docteur, à Akrass, pour commencer.",
'D1911B3':"La pyramide du carnet se trouve vers le nord, mais...",
'D1911CF':"Ce passage souterrain mène-t-il à la pyramide ?",
'D1911F0':"Le carnet cite la cité souterraine, Stonehenge, Kulha",
'D19120E':"et la pyramide.",
'D191215':"Y aurait-il un Oopart dans la pyramide ?",
'D191231':"Quatre Ooparts trouvés. Encore trois lieux.",
'D19124E':"Le carnet cite la cité souterraine, Kulha et Stonehenge.",
'D19127D':"Enfin, on va revoir Papa !",
'D191295':"Oui. Il est à Rekur. Enfin, on va le revoir...",
'D1912BA':"Papa est à Rekur. Enfin, on va le revoir...",
'D1912DA':"Le carnet indique Stonehenge, la grotte de Kulha et la cité souterraine...",
'D191309':"Nous avons trouvé cinq Ooparts dans cinq lieux différents.",
'D19132B':"Encore deux lieux : Stonehenge et la grotte de Kulha.",
'D191349':"Sept lieux dans le carnet. Six explorés, six Ooparts trouvés.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch36.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D190FE9':'Phrase répartie avec 190FF6.',
'D190FF6':'Suite de 190FE9 ; source JP commune.',
'D191016':'Liste dans l’ordre japonais, répartie avec 191036.',
'D191036':'Suite de 191016 ; source JP commune.',
'D19108F':'JP démon DONNE l’objet aux héros, pas monstre qui le prend.',
'D1910A2':'JP cristal de Goganba et statue à spirale d’or ; noms courts dans un tableau de lieux. Commande d’objet JP absente EN, nom conservé en toutes lettres pour ce brouillon.',
'D1910CD':'JP lieux liés aux énigmes déchiffrées par le père, pas crainte d’une erreur dans le carnet. Suite 1910F1.',
'D1910F1':'Suite de 1910CD ; source JP commune.',
'D191118':'Suite de 1910FB ; source JP commune.',
'D19114C':'JP question sur un trajet vers la pyramide par la maison du docteur, pas visite touristique.',
'D191177':'JP propose d’aller chez le docteur à Akrass, pas simple localisation hésitante.',
'D1911CF':'JP passage souterrain, pas forcément cité souterraine.',
'D1911F0':'Liste de lieux dans l’ordre JP ; suite 19120E.',
'D19120E':'Suite de 1911F0 ; source JP commune.',
'D19127D':'JP joie de revoir bientôt le père, pas désir contrarié de le voir.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_parcours_ooparts.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
