import json,sys,shutil
from pathlib import Path
root=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(root.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0A3D85':"La grotte s'est effondrée. On ne peut plus y entrer. Quel dommage...",
'D0A3DAC':"Il fait froid...",
'D0A3DFC':"Hé, arrête ! Ne lis pas mon carnet sans permission !",
'D0A3E27':"Hé ! Mon journal est privé !",
'D0A3E4E':"Le carnet de Habalt.",
'D0A3E67':"Il ne parle que de Mora !",
'D0A3E7E':"Le journal de Habalt.",
'D0A3E9B':"Hé ! Ne cassez pas mes tonneaux !",
'D0A3ECF':"Papa et Maman sont rarement à la maison. Je suis toujours toute seule...",
'D0A3EF1':"Je ne suis contente que lorsque vous venez jouer avec moi...",
'D0A3F60':"Bien sûr ! On viendra souvent !",
'D0A3F7E':"Désolé... On rentre à Tania. On ne pourra plus venir aussi souvent.",
'D0A3FAE':"Reviens jouer demain !",
'D0A3FC5':"Mais je ne suis contente que quand vous venez jouer...",
'D0A3FEF':"C'est mon argent de poche...",
'D0A4063':"5 Giv rendus.",
'D0A408B':"Si tu entres tout crotté, mon lit sera plein de boue...",
'D0A40F1':"Oh ! Mon cœur brûle d'amour pour toi !",
'D0A411A':"Je m'entraîne à déclarer mon amour à Mail.",
'D0A413D':"Habalt élève une chèvre. Il a de la chance !",
'D0A4156':"J'élève une grenouille trouvée dans les buissons !",
'D0A4185':"X ouvre les statistiques. Gauche et droite changent de personnage. L et R le font tourner.",
'D0A41C0':"C'est bien ça ?",
'D0A41C7':"J'ai trouvé un papier qui dit ça. Qu'est-ce que ça veut dire ?",
'D0A4206':"Tout a brûlé...",
'D0A4226':"Va voir devant chez Papi.",
'D0A4246':"Une fille ? Elle a traversé le pont.",
'D0A429E':"Je vais redonner vie à cette ville !",
'D0A42BC':"Je vais appeler tout le monde. Petit à petit, on lui rendra sa beauté d'autrefois !",
'D0A4339':"On reconstruit la maison ! En s'y mettant tous, ce sera vite fait !",
'D0A436B':"On ne peut pas rester indéfiniment chez les autres. Construisons une maison pour nous tous !",
'D0A43B4':"Allez ! Bâtissons une maison !",
'D0A4497':"Oh ! C'est incroyable, frérot !",
'D0A44B7':"Une pousse d'épée.",
'D0A44C4':"La graine que tu as enterrée avec ton grand-père a germé ?",
'D0A44E6':"Oui, sûrement !",
'D0A4593':"C'est...",
'D0A459C':"Une pousse d'épée...",
'D0A45AA':"La graine d'épée qu'on a enterrée avec Papi a fini par germer ?",
'D0A45E2':"La ville est en ruines... Et pourtant, une petite pousse vient d'y naître...",
'D0A4610':"Compris, Papi. Je vais sauver Papa !",
'D0A463B':"Allons-y.",
'D0A465E':"Y a une carte dans ce carnet !",
'D0A4678':"Elle est sale, mais on dirait Temuria, le continent du nord.",
'D0A4698':"Le continent de Temuria...",
'D0A46AB':"On va prendre le bateau ?",
'D0A46C0':"Oui. Allons au port de Gorgobina.",
'D0A46F8':"Cet arbre !?",
'D0A4735':"La graine plantée avec Papi ! Elle est géante ! Génial !",
'D0A47A3':"Papi...",
'D0A47AD':"On fait quoi, frérot... ?",
'D0A47CA':"Retournons auprès de Papa.",
'D0A4800':"Des livres.",
'D0A480C':"Il est écrit que le bac à sable de Rouen est grand et magnifique !",
'D0A4997':"Ne touche pas à ça ! Descends donc t'entraîner !",
}
file=root/'projet_fr.json';project=json.loads(file.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={r['id']:r for r in project['entries']}
def wrap(text):
 lines=['']
 for word in text.split():
  attempt=(lines[-1]+' '+word).strip();width=p.encoded_widths(c.encode(attempt),rom,font)[0]
  if width>(216 if len(lines)==1 else 224) and lines[-1]:lines.append(word)
  else:lines[-1]=attempt
 return '\n'.join(lines)
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=wrap(text)
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' | '+repr(row['french']))
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(file,'work/projet_fr_before_dialogue_batch3.json')
for ident,text in rows.items():
 row=byid[ident];assert not row['french'],ident
 row.update(french=wrap(text),status='draft');row['note']+=' Brouillon confronté au japonais ; mise en lignes adaptée au cadre anglais existant. Contexte visuel à relire.'
notes={
'D0A3FAE':'JP : demande de revenir jouer demain, et non promesse de rendre visite.',
'D0A40F1':'JP : déclaration d’amour enflammée ; la frayeur a été ajoutée en anglais.',
'D0A413D':'かってる : il élève déjà une chèvre, plutôt que projet d’achat.',
'D0A4156':'JP : le locuteur élève une grenouille qu’il a trouvée en frappant les buissons. F8:1678 est figé dans la traduction anglaise.',
'D0A4185':'Instruction JP X, croix gauche/droite, L/R. La seconde page anglaise est conservée comme petite confirmation.',
'D0A4206':'JP : tout a brûlé ; ne confirme pas que tout le monde est mort.',
'D0A4610':'JP : le héros répond à son grand-père et promet d’aller sauver son père ; ne s’adresse pas au père. Délais F8:1A présents en JP mais déjà supprimés par le hack anglais.',
'D0A46C0':'JP : ゴルゴビナ, Gorgobina. Le nom anglais Oceania doit être harmonisé dans les autres occurrences.',
'D0A4997':'JP : ne pas toucher aux alentours et descendre s’entraîner ; pas simplement cesser de paresser.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
file.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_rouen3.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(rows),'répliques ajoutées')
