import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0EE90D':"Pour la salle des banquets, entrez par ici.",
'D0EE92E':"Avec un peu de beau temps, j'aurais peut-être le coeur plus léger...",
'D0EE968':"Désolé, mais on vous défie !",
'D0EE9B2':"Je plaisante ! Ah, c'est amusant de taquiner les enfants !",
'D0EEB1D':"À quoi sert donc Stonehenge, derrière le château ?",
'D0EEB41':"Mon corps se raidit. Impossible d'approcher Stonehenge.",
'D0EEB68':"<F8:1679> projette du jus somnifère alentour en percutant sa cible. Gare à vous !",
'D0EEB9F':"Et si on projetait l'ennemi sur un piège avec une hache ? Bonne idée, non ?",
'D0EEBD3':"Pardon de vous parler de si haut ! Sur cette table, je me sens important. Quel bonheur !",
'D0EEC0F':"Hahaha !",
'D0EEC1D':"Que de choses inquiétantes ! J'aimerais garder l'esprit léger...",
'D0EEC54':"L'armure est lourde. Il faut bien se reposer un peu comme ça. Aaaah...",
'D0EEC8C':"Aaaah... S'allonger sans rien faire, c'est le meilleur repos...",
'D0EED42':"La salle des banquets. Entrez donc.",
'D0EED58':"Attendez dans la salle des banquets.",
'D0EEDAA':"Allons, allons ! Je suis occupée. Ne me dérangez pas ! Miam, miam...",
'D0EEE13':"Vous ne passerez pas !",
'D0EEE27':"Sa Majesté est sortie !",
'D0EEEAD':"Pour le banquet, au deuxième étage.",
'D0EEEC0':"Sans la permission du roi, je ne peux vous laisser passer.",
'D0EEF0E':"Vous avez vu Stonehenge ? Je l'étudiais. Rien que pour ça, on m'a arrêté !",
'D0EEF43':"Je suis spécialiste de Stonehenge.",
'D0EEF57':"Pour moi, Stonehenge agit comme un traitement par moxibustion.",
'D0EEF75':"La moxibustion stimule les points du corps pour en modifier l'énergie. De même, ces pierres",
'D0EEFB0':"amplifient l'énergie de la terre.",
'D0EEFBA':"En clair, Stonehenge stimule les points vitaux de la planète, comme la moxibustion.",
'D0EEFE6':"On peut ainsi augmenter ou réduire",
'D0EF006':"la force d'attraction de la terre.",
'D0EF015':"Il existerait un outil antique capable de réduire",
'D0EF035':"l'attraction de la terre.",
'D0EF03C':"D'après la légende, cet outil s'appelle la Carte Chatren.",
'D0EF0B7':"J'ai tenté de la convaincre, en vain.",
'D0EF0CE':"La vérité risquerait de faire perdre la raison à Shirururin, déjà si meurtrie.",
'D0EF101':"Mais <F8:0C01> ne peut rester le prince éternellement...",
'D0EF123':"Shirururin dort. Emmenez <F8:0C01> discrètement.",
'D0EF14B':"C'est la seule solution.",
'D0EF167':"Évitez que Shirururin vous voie. Je m'occuperai du reste.",
'D0EF192':"Partez avant que Shirururin ne vous voie ! Vite, je vous en prie !",
'D0EF406':"Attendez.",
'D0EF419':"Où allez-vous ? Où emmenez-vous mon fils ?",
'D0EF483':"Mon cher... C'est fini.",
'D0EF4A9':"C'est fini... Mon prince est parti là où mes mains ne peuvent plus l'atteindre, n'est-ce pas ?",
'D0EF4DD':"Je le sais. Mais je me sens si seule, si triste... Quand je me surprends à chercher mon prince, je ne comprends plus rien.",
'D0EF52D':"Mais mon enfant ne voudrait pas me voir pleurer éternellement.",
'D0EF564':"Pardonne-moi, <F8:0C01>. Tu es un si gentil garçon. Reviens quand tu veux. Tu seras le bienvenu.",
'D0EF5A6':"Au revoir...",
'D0EF5B7':"Je reviendrai jouer. Merci... Maman.",
'D0EF5D3':"Merci, <F8:0C01>.",
'D0EF622':"Euh... Shirururin. Je ne pars qu'un instant. Enfin, j'ai des devoirs à remplir...",
'D0EF669':"Shirururin, voyons... Si nous envahissons Tohto, nous aurons un château magnifique. Alors...",
'D0EF6AC':"Shirururin...",
'D0EF6D5':"Merci à vous tous.",
'D0EF6E2':"Revenez jouer quand vous voulez.",
'D0EF74B':"Soyons clairs. Nous venons de Tohto. Donnez-nous des renseignements sur le château.",
'D0EF78F':"Alors, deux ou trois questions.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch16.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0EEB68':'JP la grenouille percute et projette du jus somnifère alentour, pas ennemi esquivant une attaque.',
'D0EEB9F':'JP stratégie précise : projeter sur un piège avec une hache.',
'D0EEBD3':'JP sentiment d’importance en hauteur, pas excitation incontrôlable. Suite EEC0F.',
'D0EEC0F':'Suite de EEBD3, source JP commune.',
'D0EED58':'JP attendre dans la salle des banquets, pas attendre la fin du repas.',
'D0EEF57':'おきゅう : moxibustion ; ツボ désigne les points vitaux, pas des urnes. Explication développée dans EEF75/EEFB0/EEFBA.',
'D0EEF75':'JP stimulation des points du corps par moxibustion. Suite EEFB0 ; ni repos dans un vase ni urne.',
'D0EEFB0':'Suite de EEF75, source JP commune.',
'D0EF006':'Suite de EEFE6, source JP commune.',
'D0EF035':'Suite de EF015, source JP commune.',
'D0EF03C':'Nom harmonisé avec I131 Carte Chatren ; commande JP absente de l’anglais, nom écrit en toutes lettres.',
'D0EF4DD':'JP solitude et chagrin, sans jugement de sottise. Quelques octets de la vue JP sont imparfaitement décodés : passage à revoir sur capture originale.',
'D0EF622':'La vue JP dit 王子 (prince), anglais roi. Rôle omis dans ce brouillon pour éviter de trancher sans capture originale ; devoirs conservés.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_stonehenge_reine.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
