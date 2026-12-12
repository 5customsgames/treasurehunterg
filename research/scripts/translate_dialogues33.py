import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D15E5D9':"Mon fils est au château. Il va partir se battre, paraît-il.",
'D15E5F8':"Faire la guerre dans un moment pareil... Quelle idée !",
'D15E626':"Il est parti vers la grotte du nord-est. Il parlait d'un mur où placer la tablette de pierre. Depuis, il n'est pas revenu !",
'D15E663':"Un homme blessé est passé en courant. Un vrai héros meurtri... Il avait fière allure !",
'D15E6C3':"Tu as frappé ! Bravo ! Les jeunes entrent sans permission et fouillent dans les armoires, de nos jours !",
'D15E70D':"Mais toi, tu as frappé avant d'entrer ! Bravo ! Une récompense !",
'D15E74A':"Tu as frappé ! Je voudrais te récompenser, mais tes sacs sont pleins.",
'D15E778':"Quel dommage !",
'D15E78A':"Tu es couvert de boue et d'égratignures. Mais après une chute, il suffit de se relever !",
'D15E7BE':"Ces jeunes ! Tous malpolis !",
'D15EAEB':"Ce vieux monde périra. Le Serpent-Monde Jormungand va sortir de son sommeil !",
'D15EB28':"Sur les ruines de l'ancien monde, un monde dominé par les ténèbres sera rebâti !",
'D15EB73':"Sentez la terre trembler. Écoutez les cris venus de ses profondeurs.",
'D15EBA7':"Que se passe-t-il ? Pourquoi Jormungand est-il incomplet ?",
'D18F6EF':"Ces monstres m'épuisent ! Je n'ose même plus sortir me promener.",
'D18F71D':"Un blessé séjourne ici depuis longtemps. Il ne m'a pas payé. Ça m'inquiète un peu...",
'D18F75C':"J'ai essayé de le retenir, mais votre père tenait absolument à partir. Il est sorti.",
'D18F78E':"Où ça ?",
'D18F796':"Aucune idée. Ces derniers jours, il marmonnait des choses sur la cité souterraine et Stonehenge.",
'D18F7D8':"C'était votre père ? Alors, je vais vous remettre ses affaires.",
'D18F821':"Sacs pleins ! Juste la tablette de pierre, alors.",
'D18F84E':"Il tenait beaucoup à cette tablette de pierre et parlait de la cité souterraine.",
'D18F8F0':"Oh ! <F8:0C00>, <F8:0C01> !? Je suis votre père, c'est bien ça ?",
'D18F917':"Mais oui ! Tu t'es aussi cogné la tête, Papa ?",
'D18F92F':"Que faites-vous ici ? Où suis-je ? Au paradis ?",
'D18F952':"Non, à Rekur.",
'D18F95E':"Ah, bien sûr, bien sûr. Je dois me dépêcher...",
'D18F97E':"Jormungand ne doit pas revenir ! Le monde périrait... Argh...",
'D18F9B1':"Papa ! Pas dans ton état !",
'D18F9CA':"Mais non, je vais bien. Il me faut les sept Ooparts pour gagner l'Arbre-Monde en Oiseau de fer...",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch33.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D15E5F8':'JP regret de faire la guerre maintenant, pas approbation d’une guerre occasionnelle.',
'D15E626':'JP proche parti chercher le mur où insérer la tablette et non revenu ; pas inscription indéchiffrable à gauche de l’entrée.',
'D15E663':'JP admire un héros blessé, pas simplement difficulté de courir.',
'D15E74A':'JP les sacs du joueur sont pleins ; le locuteur possède une récompense. Suite E778.',
'D15E778':'Suite de E74A ; source JP commune.',
'D15E78A':'JP s’adresse au joueur couvert de boue et d’égratignures ; aucun pickpocket blessé entré à l’auberge.',
'D18F71D':'JP aubergiste inquiète du blessé qui n’a pas payé, pas conseil général de soins ou de prix.',
'D18F796':'JP le père parlait des lieux les jours précédents, pas preuve qu’il y est arrivé.',
'D18F821':'JP sacs pleins, seule la tablette est remise ; anglais minimise à tort les affaires du père.',
'D18F84E':'JP tablette précieuse et propos sur la cité, pas clé explicitement confirmée.',
'D18F8F0':'JP se demande s’il est leur père, formulation comique ou confusion conservée.',
'D18F952':'Rekur retenu comme nom français de レクル, cohérent avec le nom anglais pour les prochains passages.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_rekur_auberge.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
