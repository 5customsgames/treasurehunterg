import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D02971E': '  <F8:0C01>, ça va ?', 'D029730': '  O-oui... Non... Beuuurk...', 'D029750': 'Pour vomir, allez derrière ! Pas devant ! Je ne veux pas avaler votre vomi !', 'D02981D': "Je voudrais me reposer. L'île des Koropokkuru est proche. Faisons-y halte.", 'D029854': "  L'île des Koropokkuru !? C'est là que se trouve leur grotte ?", 'D029883': "Je n'en sais rien. Je n'ai jamais mis les pieds sur l'île.", 'D029A34': "La mer est trop chaude...", 'D029A67': 'De plus en plus étrange ! Le courant semble se déchaîner !', 'D029AB1': 'Attention à ne pas tomber !', 'D029B0A': '  Oukikikikiii !', 'D029B1F': 'Restez dans le trou !', 'D029CDE': "Impossible d'avancer !", 'D029CFB': '  Mais oui ! Le Cristal de Goganba !', 'D029D1A': "  C'est ça ! Le cristal qui calme la mer !", 'D029D4D': 'Oh ! Les vagues se sont calmées ! Vous avez un objet formidable !', 'D029D76': '  Ouf... On est sauvés !', 'D029D97': '  Q-quelque chose cloche !?', 'D029DF9': "  Qu'est-ce que c'est !?", 'D029E10': '  Aaaah ! Une surfeuse avec une énorme tête !', 'D029F19': '  Monsieur Baleine saigne...'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch53.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D029750': 'JP si vous vomissez allez derrière, pas annonce du souffle de la baleine ; ne veut pas boire leur vomi.', 'D02981D': 'コロボックル Koropokkuru harmonisé aux dialogues déjà traduits.', 'D029B1F': 'JP impératif entrer/rester dans trou, pas constat que quelqu’un est passé au travers.', 'D029CDE': 'JP ne peut avancer, pas mer immobile.', 'D029CFB': 'JP rappelle Cristal de Goganba I130, absent du sens anglais.', 'D029D1A': 'JP pouvoir de calmer la mer, pas comparaison eau claire comme cristal.', 'D029D4D': 'JP vagues calmées grâce objet, pas énorme vague approche. Cohérence cristal restaurée.', 'D029E10': 'JP surfeuse à grosse tête, pas visage au milieu d’une vague.', 'D029F19': 'JP baleine saigne ; pauses JP absentes du flux anglais conservé.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_cristal_mer.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')






