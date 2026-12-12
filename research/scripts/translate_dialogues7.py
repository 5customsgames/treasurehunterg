import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0AC183':"Arrêtez ! Je vous donnerai des vêtements !",
'D0AC1D3':"Je doute qu'on trouve des bonbons.",
'D0AC1EB':"Il y a peut-être autre chose.",
'D0AC228':"Fouillons encore la salle des aventures ! Y a peut-être des bonbons !",
'D0AC254':"La Grande Encyclopédie du fauchage... Quel drôle de livre !",
'D0AC300':"Secrets du monde antique. On ignore à quoi servaient bon nombre d'objets anciens... Hmm...",
'D0AC349':"D'un arbre géant tombèrent trois graines, devenues les vies du matin, du midi et de la nuit... Je n'y comprends rien.",
'D0AC38F':"La grande guerre d'autrefois a fait disparaître bien des civilisations. Puis de nouvelles sont nées, dit ce livre.",
'D0AC3D1':"Les Lieux tordus du monde... Ça parle aussi de la forêt des Chats, à l'ouest de Tania !",
'D0AC40B':"Les Grandes Aventures de Gamrius VI... Ça a l'air intéressant !",
'D0AC431':"Gamrius ? C'est peut-être un de nos ancêtres !",
'D0AC456':"Encyclopédie des urnes. Posée, l'urne d'exil apparaît et téléporte les gens alentour...",
'D0AC4A0':"Une vie d'attaques à coups de crocs... Voyons voir...",
'D0AC4BB':"Les crocs infligent des dégâts à la cible devant soi grâce à leur pouvoir. Mais attention ! Ce ne sont pas de simples armes.",
'D0AC4FD':"Moins on a de PV, plus le croc est puissant. Un objet divin pour les cas désespérés ! On peut aussi le lancer.",
'D0AC549':"Les Étranges Poupées de l'univers. Voyons voir...",
'D0AC566':"La poupée joyeuse rend des PV aux personnes proches. La poupée meurtrie, elle, leur en fait perdre.",
'D0AC5B0':"À partir d'ici, il faut réfléchir pour gagner les combats... Mais qu'est-ce que c'est que ce livre ?",
'D0AC5EC':"Inutile d'accumuler de l'EXP : servez-vous de votre tête au combat ! Mais quel est ce livre ?",
'D0AC626':"Tout sur les bottes puantes !? C'est quoi, ce livre ?",
'D0AC645':"La confusion des bottes puantes ignore la résistance et les objets portés. Ce qui pue pue, un point c'est tout !",
'D0AC68A':"Tout est en écriture ancienne. Impossible de lire !",
'D0AD403':"Elle dit qu'elle va nous dévorer.",
'D0AD420':"Quoi !? <F8:0C02> ! Tu parles aussi aux plantes !?",
'D0AD452':"Kyou kyou ! Kyoukyou !",
'D0AD470':"Elle veut se réconcilier.",
'D0AD48A':"Toi aussi, tu parles aux fleurs, <F8:0C01> !?",
'D0AD4AB':"C'était pour rire !",
'D0AD4D8':"Gaâ... Gaâ... Vous feriez mieux de ne pas venir ici. Gaâ... Gaâ...",
'D0AD4FC':"Depuis la grande guerre, je suis coincé ici, sous cette forme, incapable de bouger.",
'D0AD524':"Gaâ... Gaâ... Je voudrais en finir... C'est affreux.",
'D0AD54A':"Pourquoi ne puis-je pas mourir ? Le temps passe, et je suis toujours en vie. Pourquoi ? À cause de cette guerre ?",
'D0AD593':"Nous avons détourné les forces de la nature. Nous ne pouvons mourir et devons expier ainsi.",
'D0AD5E8':"Vous cherchez une grenouille prodige ? La princesse sait peut-être où en trouver. Mais elle ne reçoit pas des gens comme vous !",
'D0AD625':"Elle s'emporte vite, en plus ! Vous feriez mieux de rentrer. Allez, rentrez !",
'D0AD64E':"Nous étions humains... Comment a-t-on pu devenir ça ?",
'D0AD68E':"Le raz-de-marée de Hilhaide nous a transformés. Hiiin...",
'D0AD6C4':"Depuis le raz-de-marée de Hilhaide, nous ne pouvons plus mourir. Jamais... Hiiin...",
'D0AD70A':"Tu sais ce qui suit la mort ?",
'D0AD727':"Menteur ! Tu n'en sais rien !",
'D0AD73E':"Il ne se passe rien. On disparaît, voilà tout. Il n'y a rien... C'est ce que je crois.",
'D0AD776':"Tu sais ce qui suit la mort ?",
'D0AD793':"Ah bon ? Incroyable...",
'D0AD7A2':"Il ne se passe rien. On continue de vivre éternellement. Seul le corps meurt.",
'D0AD7D9':"Ne cassez pas les urnes, je vous en prie ! C'est si dur de les refaire !",
'D0AD805':"Vous avez cassé une urne ? Bah, ce n'est pas grave. On en refera une.",
'D0AD838':"Vous pouvez casser toutes les urnes que vous voulez. Il suffit de les refaire.",
'D0AD86D':"L'urne ! L'urne ! L'UUURNE ! Vous l'avez cassée ! Incroyable ! AAAAAH ! Non, mais !",
'D0AD8A8':"Tu t'intéresses aux urnes ? Hiiin... Au sol, elles sont couchées. Une fois posées, elles sont debout. Hiiin...",
'D0AD8E1':"Debout, elles s'activent après un compte à rebours. Éloigne-toi en cas de danger. Hiiin...",
'D0AD927':"Ton singe sait jouer du violon, à ce que je vois. Hiiin...",
'D0AD94B':"Son air d'illusion touche une cible située à une case de lui ! Hiiin !",
'D0AD9AA':"Autrefois, j'étais humaine, moi aussi. J'étais la princesse d'Atlantis, figurez-vous !",
'D0AD9DD':"Jamais je n'aurais rêvé finir ainsi... Mais je suis bien comme je suis, désormais.",
'D0ADA05':"Je veux vivre tranquillement ici. Ne venez pas me déranger.",
'D0ADA28':"Vous venez pour les grenouilles ? La grenouille prodige dort dans un bourgeon près du marais.",
'D0ADA5B':"Si vous pouvez la rapporter, eh bien, prenez-la donc ! Hé hé hé !",
'D0ADAD2':"N'approchez pas ! Ce n'est pas un endroit pour les étrangers !",
'D0ADAF2':"Insolents !",
'D0ADB05':"Sans huile, cet escalier secret me brise les reins !",
'D0ADB37':"Vous voulez l'escalier ? Ce fauteuil bouge par à-coups et me cogne les reins ! Ça fait mal ! Enfin, soit...",
'D0ADCBD':"Frérot ! Les bourgeons remuent !",
'D0ADCD9':"Ils se sont amusés comme des fous à Gorgobina, paraît-il.",
'D0ADCF3':"Et si on s'amusait aussi ?",
'D0ADD70':"C'est écrit qu'il a pris le bateau à Gorgobina pour aller sur le continent du nord, hein ?",
'D0ADE69':"Cessez de vous débattre ! Livrez-nous cette fille, et nous épargnerons les autres !",
'D0ADEA2':"Qui es-tu ? Pourquoi nous poursuis-tu !?",
'D0ADEC1':"Pour l'amour du Roi obscur !",
'D0ADED6':"Monstres ! Écrasez-les !",
'D0ADF8A':"Quelle honte ! Quelle humiliation ! Argh... Quelle bande d'incapables !",
'D0ADFBF':"Si vous ne les tuez pas, le Roi obscur me punira ! Alors, faites un effort !",
'D0ADFFA':"Venez, frères Signifié et Signifiant !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font)
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' | '+repr(row['french']))
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch7.json')
for ident,text in rows.items():
 row=byid[ident];assert not row['french'],ident
 row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; mise en lignes adaptée au cadre anglais existant. Contexte visuel à relire.'
notes={
'D0AC183':'JP : promet des vêtements pour faire cesser les coups ; pas des larmes.',
'D0AC300':'JP : usage inconnu de nombreux objets anciens ; la leçon morale de la version anglaise a été ajoutée.',
'D0AC349':'JP : trois graines devenues les vies du matin, du midi et de la nuit. Glyphes 朝/昼/夜 lus directement.',
'D0AC40B':'6世 : Gamrius VI, pas sixième siècle.',
'D0AC456':'JP : pose au sol et téléportation de l’urne d’exil ; aucune urne funéraire.',
'D0AC4BB':'JP : le pouvoir du croc inflige des dégâts devant soi, sans mention explicite de la résistance de la cible.',
'D0AC4FD':'JP : puissance accrue quand les PV de l’utilisateur sont faibles ; relation inverse omise en anglais.',
'D0AC566':'ぼこぼこ : poupée meurtrie, cohérence avec I118 ; pas simplement expression triste.',
'D0AD593':'JP : nous avons déformé les forces de la nature et devons expier ; responsabilité collective, pas seulement vous.',
'D0AD68E':'ヒルハイデ : Hilhaide, transcription provisoire à harmoniser (anglais Hilbade).',
'D0AD727':'JP : accuse l’interlocuteur de mentir et de faire le savant ; sens inversé en anglais.',
'D0AD8A8':'JP : distingue urne couchée et urne posée debout ; aucun collage des morceaux.',
'D0AD94B':'JP : mélodie d’illusion sur une seule cible à une case ; pas état confusion ni zone entière.',
'D0ADA28':'JP : la grenouille prodige précise dort dans un bourgeon près du marais ; noms figés car commandes d’objet supprimées dans l’anglais.',
'D0ADB05':'JP : manque d’huile, escalier secret et chocs dans les reins ; pas simple invitation à descendre.',
'D0ADF8A':'JP : honte et humiliation devant l’incompétence ; pas question de force des héros ni menace de mort.',
'D0ADFBF':'JP : c’est la locutrice qui sera punie par le Roi obscur, pas tout le groupe.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_livres_foret.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(rows),'répliques ajoutées')
