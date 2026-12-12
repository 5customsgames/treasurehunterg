import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0BCB3D':"Vous devez être épuisés. Reposez-vous au premier étage.",
'D0BCB61':"Merci ! Nous voilà en pleine forme !",
'D0BCB74':"Je vous en prie.",
'D0BCB82':"Mais pourquoi on vous embêtait ?",
'D0BCB98':"Parce que je suis un castrat.",
'D0BCBAD':"Un castrat ?",
'D0BCBB8':"Je suis chanteur de cour. Depuis l'enfance, on ne me traitait pas en être humain. On me formait comme un instrument.",
'D0BCBF2':"Garder une voix de soprano, comme un enfant, mais avec la puissance vocale d'un adulte.",
'D0BCC24':"Aujourd'hui, j'enseigne la musique aux enfants de cette ville. Mais je crains que tout soit fini.",
'D0BCC87':"Je ne peux m'opposer au pouvoir du roi. On me ramènera de force.",
'D0BCD5F':"Maître ! Youpi !",
'D0BCD78':"Le maître a une voix aussi belle que celle de Rion !",
'D0BCD9C':"Un chanteur légendaire. Sa belle voix pouvait repousser les mauvais esprits. Tu ne connais pas cette légende ?",
'D0BCDD1':"Tu n'as pas vu la stèle dehors ?",
'D0BCDF7':"Bonjour, maître !",
'D0BCE20':"Nous sommes orphelins.",
'D0BCE5E':"Les monstres ont tué toute ma famille.",
'D0BCE85':"Maître Falua ! C'est l'heure du chant choral !",
'D0BCEB0':"Maître Falua et nos amis, c'est notre famille.",
'D0BCEEA':"Chanter, c'est bien. Mais...",
'D0BCF26':"On lit : La belle voix de Rion scelle les mauvais esprits.",
'D0BCF4E':"Mais de côté, on voit mal.",
'D0BCF67':"C'est cassé. Illisible.",
'D0BD02F':"Falua, cachez-vous vite !",
'D0BD043':"Le roi et ses soldats sont tout près !",
'D0BD05C':"Je vois...",
'D0BD077':"Ah ! Quel est ce bruit !?",
'D0BD086':"Ils sont déjà là ?",
'D0BD0B5':"T'es trop collant ! Renonce !",
'D0BD0E3':"Ce sont les voix de Falua et des enfants !",
'D0BD0FF':"Les mauvais esprits souffrent !",
'D0BD119':"C'est le moment !",
'D0BD1BC':"Falua ! Je sais que tu es là ! Montre-toi !",
'D0BD1ED':"Quoi !?",
'D0BD3F6':"Qu'est-ce qui est sorti !?",
'D0BD4EF':"Ouah ! C'est quoi, ça ?",
'D0BD71E':"Pourquoi m'avoir sauvé ? Tu aurais pu rester caché.",
'D0BD73D':"Et cette voix... Tu t'es abîmé la gorge à chanter avec tant de force.",
'D0BD76D':"Un castrat à la voix brisée n'a pas sa place à la cour.",
'D0BD791':"Reste ici enseigner le chant aux enfants. C'est un ordre !",
'D0BD7C0':"Je rentre ! Soldats, êtes-vous prêts ?",
'D0BD7FA':"Ils sont morts ?",
'D0BD80B':"Hé, vous, les héros !",
'D0BD81F':"Escortez-moi donc jusqu'au château. Vous serez récompensés, bien sûr.",
'D0BD868':"Si des monstres nous attaquent, protégez-moi ! Compris ?",
'D0BD887':"Je déteste avoir mal ! À la moindre douleur, je me fais sauter avec cette bombe !",
'D0BD92F':"Majesté...",
'D0BD942':"Hein ? A-alors...",
'D0BD955':"... Merci infiniment !",
'D0BD96D':"Merci.",
'D0BD97E':"Merci ! Revenez nous voir pour jouer !",
'D0BD99B':"On chantera ensemble, promis !",
'D0BD9B6':"Les amis, petit singe : merci !",
'D0BD9DE':"On est si contents ! Maître Falua peut rester avec nous !",
'D0BDA10':"C'est amusant de chanter. Moi, j'aime bien m'amuser !",
'D0BDA5B':"On dit que le son de cette épée ressemble parfois à une voix qui chante.",
'D0BDA81':"Je ne mérite pas une telle arme. Emportez-la pour vous remercier de votre aide.",
'D0BDFD8':"Encore un cristal !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch12.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0BCBB8':'JP : traité comme un instrument et non comme un être humain ; aucune décision volontaire de rejeter une vie normale.',
'D0BCC87':'JP retour forcé imposé par le pouvoir royal, pas décision de rentrer chez soi.',
'D0BCD78':'リオン : Rion, nom du chanteur légendaire ; anglais Lion.',
'D0BCF4E':'JP angle de vue latéral difficile, pas texte abstrait ou vague.',
'D0BD73D':'JP gorge abîmée par un chant forcé ; anglais inverse le sens en louant une gorge puissante.',
'D0BD9B6':'JP remercie garçons, jeune fille et singe ; formule condensée au cadre d’une ligne, singe conservé.',
'D0BDA81':'不相応 : arme trop prestigieuse pour lui, pas simplement inutile. Objet exact à vérifier dans la scène.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_falua.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
