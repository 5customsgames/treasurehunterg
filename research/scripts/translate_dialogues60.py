import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D09D57C': 'Les monstres causent une pénurie. Les prix ont doublé. Désolé !', 'D09D5E9': "Merci ! Voici 500 Giv d'avance.", 'D09D60A': 'Ramenez-le-moi, et vous aurez 1000 Giv de récompense.', 'D09D628': 'Je compte sur vous !', 'D09D645': "Si vous voyez quelqu'un qui lui ressemble, prévenez-moi.", 'D09D665': 'Je veux bien vous vendre quelque chose. Allez donc voir les articles au fond !', 'D09D6C5': 'Plus rien en stock ! Avec les monstres dans la forêt, difficile de se réapprovisionner.', 'D09D6F2': 'Vous allez bien ? Courage !', 'D09D73A': 'Alors, va chercher une grenouille en bas.', 'D09D75A': "J'ai des articles, mais vu la situation, les prix ont doublé. Ne m'en voulez pas !", 'D09D892': 'Et voici <F8:1661>. Salue Papy !', 'D09D8C4': 'Repassez me voir !', 'D09D8D3': 'Bon courage !', 'D09D8F0': 'Au travail ! Faites fortune !', 'D09D910': 'Vos poches sont déjà pleines.'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch60.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D09D5E9': 'Montant500Giv avance conservé.', 'D09D60A': 'JP attraper et ramener contre1000Giv, somme conservée.', 'D09D73A': 'JP nom grenouille dynamique absent du flux anglais ; nom commun conservé sans commande ajoutée.', 'D09D892': 'JP offre aussi objet, et saluer Papy ; commande article conservée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_commerce_recompenses.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')













