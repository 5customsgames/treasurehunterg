import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D191374':"Dernier lieu : la grotte de Kulha.",
'D19138C':"Le carnet de Papa est tout abîmé à force de le transporter partout.",
'D1913C7':"Papa a gribouillé à la fin du carnet...",
'D1913E8':"Un petit gâteau, peut-être ?",
'D1913FD':"Hahaha ! C'est toi ! Le visage de <F8:0C01> !",
'D19141B':"Et à côté, c'est toi, frérot !",
'D19142E':"Quoi !? Quel mauvais dessin !",
'D191467':"Je vous achète <F8:1642> pour 900 Giv.",
'D1914D6':"Alors, voici.",
'D1914EA':"Quel dommage.",
'D19151F':"J'achète <F8:1602> à 280 Giv l'unité. Vendez-moi les <F8:1602> que vous trouvez !",
'D19158A':"Héhé... Quelle belle pièce ! Voici <F8:04035E0170> Giv pour vous.",
'D1915C4':"Dommage... Prenez garde à ne pas vous faire attaquer la nuit, sur les chemins.",
'D1915FB':"Tu n'as qu'une dague rouillée ? Ça ne m'intéresse pas.",
'D19161C':"Je collectionne les dagues très affûtées.",
'D191648':"Grenouiiilles ! Grenouiiilles ! Joyeuses, amusantes grenouilles ! J'achète et je vends !",
'D1916FA':"Bien ! Cinq grenouilles !",
'D191739':"Pas assez de Giv ! Voyons !",
'D19174A':"Vos sacs sont pleins ! Voyons !",
'D19175E':"Je vois. À une prochaine fois.",
'D1917C1':"Bien, alors voici !",
'D1917E2':"Vous n'avez pas de grenouille. Je ne peux rien acheter.",
'D19180D':"Quelle puanteur ! Vous me cédez <F8:1651> ?",
'D191867':"Voici donc <F8:04035E0170> Giv.",
'D191883':"Je vois... J'aime tant les choses qui puent...",
'D19189A':"Avec les bottes fétides, même une grande résistance à la confusion ne sert à rien.",
'D1918C3':"N'importe qui devient confus ! Alors, vendez-les-moi !",
'D191904':"Oooh ! Ça me travaille ! Ma tête déborde de fantasmes ! Je n'en peux plus !",
'D191970':"M-merci ! Voici vos 1 200 Giv !",
'D1919B1':"Oh ! Vous n'en avez pas ! Que faire de ces fantasmes qui débordent sans jamais s'épuiser !?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch37.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D1913E8':'おまんじゅう : petit gâteau/brioche ronde suggéré par le dessin, pas demande de lecture.',
'D19141B':'JP dessin voisin représente le grand frère, pas ressemblance accrue du premier dessin.',
'D19142E':'JP qualité médiocre du dessin, pas propos jugé ridicule.',
'D19158A':'JP loue la dague, pas quantité d’un lot ; commande objet JP absente EN, désignation générique dans ce brouillon.',
'D1915FB':'JP dague rouillée et non épée longue ; cohérent avec la collection du marchand.',
'D191648':'Chant des grenouilles EN lexicalisé, JP six copies du nom objet absentes EN ; aucun ajout arbitraire de commandes.',
'D19189A':'JP bottes fétides provoquent la confusion quelle que soit la résistance ; consigne gardée avec 1918C3.',
'D191904':'JP fantasmes/imaginations envahissantes, pas délire clinique explicitement nommé.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_marchands_portraits.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
