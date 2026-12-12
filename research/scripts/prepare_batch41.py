import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
fixes={
'D0A6803':"Vous allez dans la forêt des Chats ? Je vais vous enduire de ce baume.",
'D0A6889':"Mais ne vous croyez pas à l'abri grâce à ce baume ! Tout peut arriver dans la forêt des Chats.",
'D0A95F6':"La vieille Mora a peut-être du baume glissant. Mais elle n'en mettra pas sur de sales garnements ! Hé hé !",
'D0A9630':"Mora vous a enduits de baume ? Elle est toujours aussi gentille...",
'D0AA06B':"Ils avaient un baume glissant pour échapper aux plantes carnivores.",
'D0B9C08':"Je suis Galgaga, apothicaire. Je cherche la grenouille prodige, qui vivrait dans les égouts de cette ville.",
'D0B9CF7':"Je cherche mon fils Galbani. Introuvable ! C'est un apothicaire, comme moi...",
'D0BB43B':"Il est efficace, ce remède ! Je me sens déjà bien mieux. Merci.",
'D0F2487':"Son huile donne un remède formidable. Mais avec cette jambe, impossible",
'D0F2A5A':"La forêt aux Chats !? Gare aux fleurs mangeuses d'hommes ! Un baume glissant vous protège.",
'D0F3A9D':"L'homme à l'auberge serait un célèbre apothicaire.",
}
for x in project['entries']:
 if x['id'] not in fixes:continue
 x['french']=p.wrap_dialogue(fixes[x['id']],rom,font);p.validate_translation(x,rom,font)
 x['note']=x['note'].replace('油屋 : marchand d’huile ; la grenouille prodige est nommée, pas drogue ni grossièreté.','薬屋 : apothicaire ; ancienne lecture huile corrigée.').replace('油売り : marchand d’huile comme son père, pas dealer.','薬売り : apothicaire comme son père ; ancienne lecture huile corrigée.').replace('JP huile explicitement nommée','JP 薬 : remède').replace('JP huile transformée en huile puissante','JP huile transformée en remède puissant')
 x['note']+=' Lecture directe du glyphe 1D0 : 薬 (remède), distinct de 17C油 (huile).'
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('Les marchands vendent du pétrole, pas des drogues. Monsieur Baleine','Correction de lecture en alpha 0.16 : les marchands vendent des remèdes\n(薬, code1D0), pas du pétrole. Monsieur Baleine');f.write_text(s,encoding='utf-8')
base=Path('work/translate_dialogues40.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D194BF9':"La Carte Chatren pourrait permettre d'atteindre le centre de Stonehenge. Mais ce sera dangereux, sûrement.",
'D194C26':"SÛREMENT !",
'D194C4E':"Alors, passez par la forêt de Suko. Le chemin serait de nouveau praticable.",
'D194C79':"La machine-taupe ? Elle est encore cassée !",
'D194C98':"Hahaha ! On ne peut rien faire si l'on craint l'échec ! Wahahaha !",
'D194CC0':"Je vois. Cela me va aussi.",
'D194CD7':"Pour Stonehenge, traversez la forêt de Suko ! Soyez prudents !",
'D194D0B':"PRUDEEENTS !",
'D194E47':"C'est formidable !",
'D194E56':"Combien de temps prendra le contrôle ?",
'D194E80':"Quoi !?",
'D194E97':"Zut ! Les monstres viennent même ici !?",
'D194F19':"Tout est réparé, sauf la partie motrice. Une fois <F8:1689> intégrée et les vérifications faites, il devrait voler.",
'D194F4D':"Encore deux ou trois jours...",
'D194F73':"Non... Rien ne devrait exploser...",
'D194FBA':"Les monstres ont provoqué cette explosion ?",
'D195039':"CATASTROPHE ! LES MONSTRES SONT LÀ !",
'D195065':"LES MONSTRES MONTENT ! DESCENDEZ LES ÉLIMINER !",
'D195086':"DES MONSTRES ! AVANCEZ PRUDEMMENT !",
'D1950AD':"PRENEZ CECI ! CE SERA UTILE !",
'D1950C3':"ENCORE UN ! CE SERA UTILE !",
'D195359':"Du feu ! Zut ! Remontons, pour l'instant !",
'D195374':"On remonte !",
'D1953B4':"Du feu !? Il y a de la poudre au laboratoire ! Si les flammes l'atteignent, tout est fini !",
'D1953FE':"C'est fichu. Abandonnons.",
'D19540D':"Prenez la corde pour fuir dehors.",
'D19542A':"Pas le choix.",
'D195439':"C'est de la folie ! Pas encore vérifié ! Vous ne pouvez pas",
'D195458':"jeter vos vies ainsi !",
'D195474':"Attendez ! Vous voulez mourir !?",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D194BF9':'Carte Chatren harmonisé avec I131 ; commande objet JP absente EN, nom lexical conservé.',
'D194F73':'JP affirme que rien ne devrait exploser maintenant, pas simple demande d’identification du bruit.',
'D1953B4':'火薬 : poudre, confirmé par lecture du glyphe 1D0薬 (pas 17C油). Ancienne table japonaise confondait les deux.',
'D195439':'Phrase répartie avec 195458.',
'D195458':'Suite de 195439 ; source JP commune.'}
'''+base[b:];base=base.replace('batch40','batch41').replace('dialogue_batch_robots_franken','dialogue_batch_incendie_labo');Path('work/translate_dialogues41.py').write_text(base,encoding='utf-8')
