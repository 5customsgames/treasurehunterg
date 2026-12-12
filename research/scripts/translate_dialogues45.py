import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D1A700C':"Bonne nuiiit !",
'D1A7019':"Fais de beaux rêves.",
'D1A7028':"Frérot, quel beau parleur !",
'D1A703B':"Idiot. Si tu fais des cauchemars et pleures comme une fontaine, je ne pourrai pas dormir.",
'D1A7073':"On vivait dans cette ville.",
'D1A708B':"Quelle belle ville, avec toute cette verdure !",
'D1A70A3':"La maison de Papa est au nord-ouest. Allons-y demain.",
'D1A70CA':"Allons chez Papa demain.",
'D1A70E6':"Oui, faisons ça.",
'D1A70F6':"<F8:0C03>, tu veux dormir avec moi dans le lit ?",
'D1A710B':"Oukikiii !",
'D1A7116':"Il dit qu'il a du mal à dormir sur quelque chose de mou.",
'D1A713B':"C'est quoi, un démon ? Il fait peur ? Il ne va pas nous mordre, hein ?",
'D1A716B':"Te mordre ? Tu aurais mauvais goût !",
'D1A7185':"Quoi !? Je n'ai pas mauvais goût !",
'D1A71A6':"(Ma main... Elle brille encore !)",
'D1A71BE':"<F8:0C02>, pourquoi t'agites-tu ? Tu as mal au ventre ?",
'D1A71DE':"N-non. Tout va bien.",
'D1A7208':"Sort appris : <F8:18>.",
'D1A723D':"Le carnet d'aventure de Papa... Des cartes, un journal, des énigmes... Mais quelle écriture !",
'D1A727E':"Moi aussi, j'écris mal !",
'D1A728E':"Demain, lisons-le attentivement.",
'D1A72A7':"Comment va madame Mora ?",
'D1A72BC':"Mail va mieux, tu crois ?",
'D1A72CE':"Oukikikiii !",
'D1A72D8':"Il dit qu'elle va sûrement mieux.",
'D1A72F2':"Quand je ferme les yeux, tout est noir.",
'D1A7303':"Mon coeur fait boum-boum.",
'D1A732D':"On est nés pour ressentir tant de choses, je crois.",
'D1A7355':"Oukikiii.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch45.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D1A7028':'キザ : beau parleur/poseur, taquinerie et non simple compliment de gentillesse.',
'D1A703B':'Nom dynamique de Blue en JP remplacé par deuxième personne en EN ; adresse directe tu conservée sans nom en dur.',
'D1A7073':'JP ville où ils vivaient, passé conservé.',
'D1A716B':'Nom de Blue JP remplacé par adresse directe en EN ; aucun nom en dur ajouté.',
'D1A71BE':'JP remue discrètement, pas murmure nécessairement.',
'D1A7208':'Formule courte pour laisser la place au nom de sort natif F8:18 ; apprentissage réel et largeur du nom encore à valider en scène.',
'D1A72BC':'JP Mail remise sur pied, pas seulement état général.',
'D1A732D':'JP ressentir diverses choses, pas maximiser le nombre d’expériences vécues.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_nuit_souvenirs.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')

