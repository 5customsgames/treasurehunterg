import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D05FCD2': "Mais j'ai mal partout...", 'D05FCF1': "En combat, réfléchis ! Fais lancer les potions par ceux qui sont loin de l'ennemi : ils dépenseront peu d'ACT.", 'D05FD34': 'Bêê ? Je ne vous connais pas.', 'D05FD51': 'Cot-cot ! Qui es-tu ?', 'D05FD6F': 'Des monstres bizarres apparaissent même ici, maintenant. Quel ennui !', 'D05FD9D': "Des inconnus, miaou ! Vous n'êtes pas d'Atlantis.", 'D05FDC4': 'Hiii ! Bienvenue ! On vous attendait ! Hiii !', 'D05FDEF': 'Quel souci ! Quel souci ! Sans raison précise, mais que de soucis !', 'D05FE23': 'Vivre vieux ? Grâce au temps distordu ! Hiii !', 'D05FE4F': "Vous venez de la surface, miaou ? C'est rare ! Le message de la jeune fille ailée vous est parvenu ?", 'D05FE8F': "Alertée du péril, la jeune fille ailée envoyait des messages à la surface. En vain, miaou.", 'D05FED6': "Trop d'objets à la surface ! Plus de place au coeur, miaou.", 'D05FF19': "Hiii ! Restons joyeux ! Tout finira par s'arranger !", 'D05FF45': 'Des animaux parlent aussi en surface après une fusion par phénomène Hilhaide ? Hiii !', 'D05FF84': "Vivre sans fin dans cet espace incompréhensible... Tu ne peux pas savoir comme c'est dur ! Bêê !", 'D05FFBF': 'Nous avons troublé le flux de la terre à notre profit. Voilà notre punition, miaou.', 'D094FD4': 'Mon frère ! Pardonnez-moi de mourir avant vouuus !', 'D094FFE': 'Mon frère ! Je viens vous rejoindreee !', 'D095428': 'Je suis fichuuu !', 'D0954AD': 'Mes sbires anéantis ! Vous paierez ! Au royaume des morts !'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch56.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D05FCD2': 'JP douleur malgré fierté du soldat précédent, chute de la plaisanterie conservée.', 'D05FCF1': 'JP économie ACT en faisant lancer potion au combattant loin ennemi ; EN conseil EXP incompatible écarté.', 'D05FE4F': 'JP message reçu de jeune fille ailée, pas nécessairement convocation.', 'D05FE8F': 'JP connaît péril surface, envoie messages difficilement transmis ; EN rencontre/item écarté.', 'D05FED6': 'JP coeur sans余裕 espace/disponibilité car entourés objets ; pas cadeau spécial offert.382余383裕 lus police.', 'D05FF19': 'JP bruit joyeux aide à arranger situation, aucune saison mentionnée.', 'D05FF45': 'JP question animaux fusionnés parlant aussi en surface ;18E合 lu police, Hilhaide harmonisé.', 'D094FD4': 'JP demande pardon de mourir avant frère, pas demande de sauvetage.', 'D094FFE': 'JP rejoint frère dans mort, pas appel au secours.', 'D0954AD': 'JP sbires, pas amis ; menace royaume des morts conservée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_atlantis.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')









