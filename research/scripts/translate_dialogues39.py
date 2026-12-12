import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D192DE6':"Celui de la grotte qui a explosé ?",
'D192E0A':"Bienvenue dans mon atelier !!",
'D192E28':"L'atelier de la science,",
'D192E3C':"du mystère et de la beauté !",
'D192E48':"Savez-vous qui je suis ?",
'D192E75':"Le Dr Hello, n'est-ce pas ?",
'D192E90':"Nooon ! Je suis le dernier savant fou du monde, le Dr Hellooo !",
'D192EE1':"Appelez-moi correctement : le dernier savant fou du monde, le Dr Hello !",
'D192F37':"Quel chaos quand l'Oiseau de fer s'est écrasé ici !",
'D192F5C':"Et Papa ?",
'D192F6D':"Votre père ? L'homme dans l'Oiseau de fer ? Il était ici il y a quelques jours. Gravement blessé.",
'D192FA5':"Puis, récemment, il a dit : Je dois me dépêcher ! Et il est parti.",
'D192FCB':"Si mal guéri... Comment va-t-il, dans cet état ?",
'D192FF1':"Où Papa a-t-il pu aller ?",
'D19300D':"Voyons... Il parlait de la pyramide. Mes propres recherches sur la pyramide...",
'D193058':"Quoi ? Encore un incident !? Au laboratoire, en bas !",
'D19307B':"Allons voir.",
'D1932BB':"Laboratoire du Dr Hello, dernier savant fou du monde. Entrée interdite sans motif valable.",
'D19331F':"Vous n'en avez pas !",
'D193331':"Alors, SUPPRESSION !",
'D19334E':"Passez donc.",
'D19338F':"DR HELLO TRAVAILLE. IL EST OCCUPÉ. PARTEZ.",
'D1933B6':"UNE POTION EXTRÊME ET VOUS PASSEZ. C'EST MON ÉNERGIE.",
'D193422':"Potion extrême remise.",
'D19344F':"Alors, pas d'entrée.",
'D193504':"Je suis là pour éliminer ceux qui perturbent les recherches du docteur.",
'D19357B':"Alors, je vais vous éliminer. Héhé !",
'D193596':"Ceux qui s'empressent de dire non sont suspects. Héhé !",
'D1935BA':"Tu calculais ? Qui te croirait !",
'D193623':"Je suiiiiiiiis !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch39.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D192E28':'Phrase répartie avec 192E3C.',
'D192E3C':'Suite de 192E28 ; source JP commune.',
'D192F6D':'JP père présent quelques jours auparavant et gravement blessé ; suite 192FA5 où il repart.',
'D192FA5':'Suite narrative de 192F6D ; source JP propre à ce segment.',
'D193058':'Phrase répartie avec 19307B.',
'D19307B':'Suite de 193058 ; source JP commune.',
'D1932BB':'Suite FE 1932F7 désormais extraite et traduite ; garde demande ensuite grenouille prodige, pas grenouille commune.',
'D1933B6':'JP Potion extrême source d’énergie comme condition de passage. Commandes objet absentes EN, nom lexical conservé.',
'D193596':'JP répondre non avec précipitation est suspect ; pas simple étrangeté du mot non.',
'D1935BA':'JP calcul de l’avantage personnel puis refus de croire, pas simple demande de ce qu’il pensait.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_atelier_gardes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
