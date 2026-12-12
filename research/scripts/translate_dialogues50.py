import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D1B73E5': '<F8:1A00>Sac trouvé.', 'D1C6E7F': "Rassure-toi. Nous n'allons pas le détruire !", 'D1C6E96': 'Détruire ce monde une fois... Puis le rebâtir.', 'D1C6ED4': 'Le sceau !!', 'D1C6EFC': 'Tombe à terre !', 'D1C6F19': "Plus qu'une...", 'D1C6F2A': 'Seigneur des ténèbres !', 'D1C6F43': 'Fenrir, toujours rien ? Et la dernière fée ?', 'D1C6F67': 'Pas besoin des Gardiens ! Scellez la dernière fée...', 'D1C6F91': 'Jormungand renaîtra, complet ! Les ténèbres régneront !', 'D1C6FCF': 'Vite, vite ! Amenez-la !', 'D1C73AF': 'Pourquoi... Pourquoi faut-il détruire le monde !?', 'D1C7825': "Un pilote envoyé au colosse...", 'D1C784A': 'Nous ramènerons vite la fée et le Gardien.', 'D1C787A': 'À vos ordres.', 'D1C788A': 'Pour votre nouveau monde, Seigneur. Et pour votre amour.', 'D1C7A93': 'Tu as échoué, on dirait.', 'D1C7AB0': 'Tu veux me décevoir ?', 'D1C7ACB': 'À quand la fin du vieux monde ?', 'D1C7B07': 'À ceux qui me déçoivent...', 'D1C7B18': "j'accorderai la mort.", 'D1C7B4B': 'Pardonnez-moi, Seigneur.', 'D1C7B68': 'N-non ! Sans votre amour, Seigneur, je ne peux plus vivre !', 'D1C7B94': 'Voilà pourquoi mon corps tremble sans arrêt.'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch50.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D1B73E5': 'JP 金袋 bourse/sac d’argent ; libellé court pour cadre anglais.', 'D1C6E96': 'JP détruire une fois puis reconstruire, pas restaurer gentiment le monde ; glyphes134度307破34A壊 lus directement police.', 'D1C6F91': 'JP résurrection complète de Jormungand Serpent-Monde B100, pas Bone Dino.', 'D1C7825': 'JP envoyé pilote du colosse ; glyphe34B操 confirmé dans police, ordre anglais différent écarté.', 'D1C784A': 'JP ramener fée ET Gardien, pas chercher seulement dernier Gardien.', 'D1C7AB0': 'JP 失望 décevoir, pas désespérer ; E9失138望 lus police.', 'D1C7ACB': 'JP demande quand ancien monde sera détruit, pas ordre d’y aller.', 'D1C7B07': 'Phrase JP mort aux décevants répartie sur deux cadres anglais avec1C7B18.', 'D1C7B18': 'Suite du cadre1C7B07 ; JP phrase entière correspond au premier segment.', 'D1C7B68': 'JP supplie ne pouvoir vivre sans amour du maître ; EN naissance après mort non retenue.', 'D1C7B94': 'JP corps tremble sans arrêt ; aucune joie affirmée contrairement à EN.199体 lu police.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_seigneur_tenebres.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')



