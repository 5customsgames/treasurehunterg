import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0FE54D':"Mais pourquoi construire une chose aussi gigantesque ?",
'D0FE56B':"Une chose si énorme, détruite !",
'D0FE7C7':"<F8:0C02> ! Ça va ?",
'D0FE7E5':"Tout ira bien. N'aie pas peur.",
'D0FE7FD':"<F8:0C03> aussi te dit que tout ira bien, non ?",
'D0FE823':"Le roi démon... Il est terrifiant... Je n'arrête pas de trembler.",
'D0FE846':"J'ai peur... Si peur...",
'D0FE884':"Merci.",
'D0FE973':"Non ! Même si c'est un ordre, je ne veux pas aller là où les monstres pullulent ! Brrr !",
'D0FE9B2':"Quelque chose de brillant est tombé un peu plus loin.",
'D0FEA1B':"Encore un cristal !",
'D0FEBBC':"La Carte Chatren tremble !",
'D0FEBD6':"Elle réduit l'attraction de la terre. Allez, on y va !",
'D0FEC1B':"Mon corps se raidit !",
'D0FEC2C':"Oukikiii !",
'D0FEC38':"Vers le centre, l'attraction augmente !",
'D0FEC5C':"On va être aplatis !",
'D0FEC9E':"Je sens une puissance immense au centre.",
'D0FED3B':"C'est le même objet aplati que dans la salle d'aventure de Papa.",
'D0FED62':"Papa l'a sans doute pris ici.",
'D0FEEEA':"Ouah ! Sans prévenir !?",
'D0FF027':"Trouvée ! La dernière fée !",
'D0FF052':"Scellement !!",
'D0FF079':"Zut ! Je l'ai ratée !",
'D0FF443':"Oh ! <F8:0C00>, <F8:0C01> ! Une jolie petite amie, et même un singe pour compagnon !",
'D0FF478':"Pas mal ! Vous vous débrouillez bien ! Mais que faites-vous ici !?",
'D0FF4A2':"Je vais à Stonehenge... <F8:1689> !? À vous ?",
'D0FF4D2':"Mon carnet d'aventure ! Ah ! Dignes de mes fils ! Le sang des chasseurs de trésors coule dans vos veines !",
'D0FF50C':"Allons à la tour de Babel ! Nous volerons avec l'Oiseau de fer !",
'D0FF539':"En étudiant les ruines antiques, j'ai découvert sept outils fabriqués par les Anciens pour atteindre l'Arbre-Monde.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch27.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0FE54D':'JP question sur le but d’une construction gigantesque, pas taille de l’oiseau ayant laissé des déjections.',
'D0FE56B':'JP surprise de voir une chose si immense détruite, pas refus d’en connaître davantage.',
'D0FEBBC':'JP Carte Chatren tremble, pas simple invitation à la regarder. I131 harmonisé.',
'D0FEC1B':'JP corps qui se raidit, pas force extérieure trop puissante seulement.',
'D0FEC38':'JP attraction croissante en progressant vers le centre, pas déplacement incontrôlable explicitement décrit.',
'D0FEC9E':'JP ressent une puissance ; aucun capteur technique explicitement nommé.',
'D0FF052':'封印 : cri de scellement, associé à la tentative puis au raté FF079, pas déclaration de scellement achevé.',
'D0FF079':'JP attaque ratée, pas injure aux enfants.',
'D0FF4A2':'JP va à Stonehenge et demande pourquoi ils portent la plume, pas récit d’un voyage achevé.',
'D0FF539':'JP sept outils créés POUR atteindre l’Arbre-Monde, pas artefacts abandonnés en partant.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_gravite_brown.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
