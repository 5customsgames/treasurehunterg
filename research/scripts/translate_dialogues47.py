import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D1A7597': 'Il réclame un plus beau gilet. Quel capricieux !', 'D1A75B9': 'Je peux lui en faire un ! Tu veux ?', 'D1A75D4': 'Oukikiii !!', 'D1A75DF': 'Il dit : Non merci.', 'D1A75FA': 'Frérot, frérot, frérot !', 'D1A7608': "Quoi ? Tu as l'air content.", 'D1A7619': "Héhé ! Juste pour t'appeler !", 'D1A762A': 'Idiot. Dors, maintenant.', 'D1A763D': 'Bonnyanuit !', 'D1A764B': "Hein ? C'est quoi, ça ?", 'D1A7658': "Une nouvelle façon de dire bonne nuit ! C'est moi qui l'ai inventée !", 'D1A7679': "Je n'y comprends rien.", 'D1A7687': '<F8:0C02>, <F8:0C02> ! Bonnyanuit !', 'D1A769D': 'Bonnyanuit, <F8:0C01> !', 'D1A76AB': 'Oukikikiii, oukiki !', 'D1A76B9': '<F8:0C03> dit aussi : Bonnyanuit !', 'D1A76D4': 'V-vraiment... ?', 'D1A76E4': 'Bonnyanuit.', 'D1A76F2': 'Bonnyanuit.', 'D1A7700': 'Oukikikiii, oukiki !'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch47.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D1A75DF': 'JP refus poli えんりょしておきます, pas simple hésitation anglaise.', 'D1A7619': 'JP よんでみただけ : appeler son frère pour rien, pas lui montrer quelque chose.', 'D1A763D': 'おにゃにゅみにゅー : salutation de bonne nuit inventée par Blue, pas ronflement. Adaptation Bonnyanuit reprise dans toute la conversation.', 'D1A7658': 'La réplique explique le mot inventé ; même adaptation Bonnyanuit dans les réponses.', 'D1A7679': 'JP incompréhension explicite, pas assentiment.', 'D1A769D': 'Nom de Blue présent dans le cadre anglais conservé ; le japonais dit seulement la salutation.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_bonnyanuit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')



