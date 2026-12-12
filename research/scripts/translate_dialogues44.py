import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D19677B':"Bravo, docteur !",
'D19678D':"Pour qui me prenez-vous ?",
'D1967A5':"Le dernier...",
'D1967B5':"savant fou du monde...",
'D1967C9':"Le Dr Hello !",
'D1967DA':"Exactement !",
'D1967EA':"Oukikiii !",
'D196801':"Qu'est-ce que c'était ?",
'D196812':"Oukikiii !",
'D196821':"Il dit que Hraesvelgr nous attaque !",
'D196842':"Ça se mange ?",
'D1968AE':"L'Oopart qui réduit la gravité !",
'D196CEA':"C'est quoi, ça ?",
'D196CFD':"Bifröst. Le pont arc-en-ciel reliant le monde",
'D196D1F':"des humains à l'Arbre-Monde.",
'D196D2A':"L'aurore boréale ?",
'D196D39':"Les humains l'appellent ainsi.",
'D196D54':"Les humains, dis-tu ?",
'D196D68':"La Pierre de voix parle encore !",
'D196E30':"Le ciel devient",
'D196E3E':"menaçant.",
'D196E49':"Il fait noir ! J'ai peur !",
'D196E5C':"Le vent est perturbé.",
'D196EA5':"Ou-ouaaah ! Au secours !",
'D196EBC':"Oukikikikiii !",
'D196ED3':"<F8:1688> a encore parlé !",
'D196F5E':"L'Oopart contre la confusion !",
'D197D70':"L'Oopart contre la foudre !",
'D197DB3':"L'Oopart contre la tempête !",
'D197E94':"L'Oopart pour revenir au sol !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch44.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D1967A5':'Présentation répartie en trois répliques ; ordre français le dernier / savant fou du monde / Dr Hello.',
'D196821':'フレスベルク : Hraesvelgr, harmonisé avec B101, pas Fossile.',
'D196842':'JP demande si ça se mange/si c’est bon, plaisanterie conservée ; pas question de force.',
'D196CFD':'Pont arc-en-ciel Bifröst ; phrase répartie avec 196D1F.',
'D196D1F':'Suite de 196CFD ; source JP commune.',
'D196D68':'Pierre de voix harmonisée avec I135, pas pierre étrange générique.',
'D196E30':'Phrase répartie avec 196E3E.',
'D196E3E':'Suite de 196E30 ; source JP commune.',
'D196F5E':'JP utiliser un Oopart calmant la confusion, pas apaiser une colère.',
'D197D70':'JP utiliser un Oopart calmant la foudre, consigne conservée.',
'D197DB3':'JP utiliser un Oopart calmant la tempête, consigne conservée.',
'D197E94':'JP utiliser l’Oopart de retour au sol, pas simple annonce de téléportation.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_bifrost_ooparts.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
