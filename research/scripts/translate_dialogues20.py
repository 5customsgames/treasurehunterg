import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F2F8C':"Monsieur Baleine a sûrement envie de nager, au fond de lui.",
'D0F2FB3':"Quoi !? Tortue parle aussi ?",
'D0F2FCA':"Oui. Grand-père disait que c'était à cause du tsunami de Hilhaide. Mais je n'en sais pas plus.",
'D0F2FFA':"Surtout, monsieur Baleine a perdu confiance en lui.",
'D0F301E':"Sa queue lui fait mal. Il se croit incapable de nager.",
'D0F303B':"Quand on arrête de nager, on a du mal à s'y remettre.",
'D0F307E':"Monsieur Baleine veut nager, mais sa queue le fait souffrir. Alors, il hésite à se lancer.",
'D0F30D0':"Baleine pleure...",
'D0F312C':"Bienvenue ! Misez vos grenouilles et faites fortune !",
'D0F3158':"Si vous gagnez, vous recevrez un beau prix. Mais si vous perdez, votre grenouille sera confisquée.",
'D0F319A':"Repartez avec un bel objet !",
'D0F31EE':"Observez votre grenouille et appuyez pour accélérer !",
'D0F3211':"Appuyez vite et en rythme. Passez la ligne en premier pour gagner !",
'D0F323C':"Avec la croix, changez de couloir. Sautez sur les autres grenouilles pour bondir plus haut !",
'D0F32CE':"Je prends donc une grenouille.",
'D0F32FC':"Vous n'avez pas de grenouille. Impossible de participer.",
'D0F333B':"Félicitations ! Voici votre prix : <F8:18> !",
'D0F3367':"Ah ! Dommage !",
'D0F33BC':"Avec gauche et droite, évitez la balle. Tenez jusqu'à ce que le temps atteigne zéro pour gagner.",
'D0F347C':"Déplacez-vous avec gauche et droite. Appuyez pour tirer la langue et attraper les mouches !",
'D0F34B2':"Attrapez toutes les mouches en dix essais avant la fin du temps !",
'D0F3559':"Gagnez les trois jeux, puis ramassez autant d'or que vous voulez ! Allez, croâ-croâ !",
'D0F35A3':"Le jeu du Croâ-Croâ des ténèbres !",
'D0F35F3':"Je prends une grenouille. Et c'est parti pour la course !",
'D0F3624':"Quoi !? Vous venez au monde du Croâ-Croâ des ténèbres et vous ne participez pas !?",
'D0F3684':"Je vois. Alors, bon retour. Soyez prudents !",
'D0F36A5':"Vous n'avez pas de grenouille. Impossible de participer.",
'D0F36F5':"Première place ! Bravo ! Place à la chasse aux mouches ! C'est parti !",
'D0F371E':"Bravo ! Au jeu des balles bondissantes, maintenant !",
'D0F374B':"Formidable ! Bravo ! À vous les Giv à volonté ! Ramassez vite les pièces qui tombent !",
'D0F3797':"Félicitations ! Vous avez gagné <F8:0402F61A00> Giv !",
'D0F37C2':"Dommage ! Revenez essayer !",
'D0F3873':"En route pour le monde du Croâ-Croâ des ténèbres !",
'D0F38C8':"Ce code n'est pas utilisé.",
'D0F3A5F':"J'entends la sirène alors que personne ne l'actionne ! J'ai peur... Il y a sûrement un phare fantôme !",
'D0F3A9D':"L'homme à l'auberge serait un célèbre marchand d'huile.",
'D0F3AC0':"Cette voix m'a inspiré une triste histoire. Je l'écrirai bientôt. Tu la liras, hein ?",
'D0F3AF0':"Le monde peut changer en un instant.",
'D0F3D22':"À quoi jouer ? Les monstres ont mangé mes amis. Je suis tout seul. Je me sens si seul...",
'D0F3D57':"À quoi jouer ? Et si j'allais chercher de nouveaux amis ?",
'D0F3D80':"Ouah ! Quel château de sable !",
'D0F3FEA':"J'ai peur... J'ai peur...",
'D0F4008':"Si les fées unissaient leurs forces, ces êtres maléfiques ne seraient pas si redoutables...",
'D0F4036':"Les fées ont été scellées séparément. Et les Gardiens... Que sont-ils devenus ?",
'D0F405D':"N'y a-t-il plus aucun espoir ?",
'D0F4083':"Les fées et les Gardiens réfugiés sur terre, et les habitants du pays de l'Arbre-Monde...",
'D0F40AD':"Je ne peux que prier pour qu'ils aient survécu.",
'D0F48F2':"V-vous...",
'D0F4904':"Hihihi ! J'ai brûlé la ville !",
'D0F4926':"Pourquoi as-tu brûlé la ville !? Et pourquoi Papi...",
'D0F4944':"Sur ordre de maître Hel ! Pour débusquer la fée réfugiée dans les parages. Hihihi !",
'D0F497A':"Sur ordre de Hel ?",
'D0F498A':"Hihihi ! Inutile de le savoir. Je vais vous envoyer en enfer rejoindre le vieux ! Hihihi !",
'D0F4ADE':"J'ai entendu un grand boum. Je suis venu voir, et voilà ! Qu'est-ce que c'est ?",
'D0F4B4D':"Tombé du ciel... Dessous, on serait morts !",
'D0F4B91':"Écoutez ! Écoutez-moi !",
'D0F4BAB':"Qui es-tu !?",
'D0F4BC2':"Il est bizarre, ce vieux ! Il a la voix d'une fille !",
'D0F4BE5':"Écoutez-moi.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch20.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F2FCA':'ヒルハイデ : Hilhaide, conforme au brouillon antérieur ; anglais Hilbade.',
'D0F303B':'JP réticence à reprendre après interruption, sans peur explicitement nommée.',
'D0F3211':'JP appuis répétés rapides et en rythme, arrivée en tête ; anglais attribue ici une consigne de saut du segment suivant.',
'D0F323C':'JP saut vers un autre couloir puis sur les autres grenouilles.',
'D0F38C8':'JP code non utilisé actuellement, pas nécessairement code saisi incorrect.',
'D0F3A9D':'JP marchand d’huile, pas pharmacien.',
'D0F40AD':'JP prière de survie, sans condition de prix à payer pour une victoire.',
'D0F4904':'JP se vante d’avoir brûlé la ville, pas ordre de tirer.',
'D0F4944':'JP incendie pour faire sortir une fée, pas nécessairement ordre de la brûler vive.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_casino_fees.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
