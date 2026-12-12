import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D194BF9':"La Carte Chatren pourrait permettre d'atteindre le centre de Stonehenge. Mais ce sera dangereux, sûrement.",
'D194C26':"SÛREMENT !",
'D194C4E':"Passez par la forêt de Suko. Le chemin est dégagé.",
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
'D195086':"MONSTRES ! PRUDENCE !",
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
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch41.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D194BF9':'Carte Chatren harmonisé avec I131 ; commande objet JP absente EN, nom lexical conservé.',
'D194F73':'JP affirme que rien ne devrait exploser maintenant, pas simple demande d’identification du bruit.',
'D1953B4':'火薬 : poudre, confirmé par lecture du glyphe 1D0薬 (pas 17C油). Ancienne table japonaise confondait les deux.',
'D195439':'Phrase répartie avec 195458.',
'D195458':'Suite de 195439 ; source JP commune.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_incendie_labo.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
