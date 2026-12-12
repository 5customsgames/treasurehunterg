import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0BE012':"Le deuxième...",
'D0BE10C':"Hariii !",
'D0BE160':"Qu'est-ce qu'il dit ?",
'D0BE17B':"Salut ! À bientôt !",
'D0BE196':"Il dit : À une prochaine fois.",
'D0BE1B9':"Attendez un instant. Ne bougez plus.",
'D0BE207':"Attendez, venez ici. Ne bougez plus.",
'D0BE33B':"Haririririririii !",
'D0BE358':"Hariririririii !",
'D0BE369':"Haririririiii.",
'D0BE3F3':"Haririi ?",
'D0BE3FD':"Il dit : C'est une blague ?",
'D0BE40B':"Hariririiriiiiii.",
'D0BE41C':"Il le sait parce que notre odeur est différente.",
'D0BE436':"Haririririririiiiii.",
'D0BE449':"Il nous demande de vaincre le terrible monstre qui vit dans cette grotte.",
'D0BE4CA':"Hariiii !",
'D0BE4F5':"Haririiiiii !",
'D0BE505':"Il dit que nous sommes des héros. La légende s'est répétée !",
'D0BE52E':"Des héros venus de l'île blanche, porteurs de la spirale d'or, chassèrent les monstres. La paix revint sur cette île.",
'D0BE571':"C'est une histoire transmise sur l'île des Koropokkuru.",
'D0BE5B2':"Harihariharii.",
'D0BE5C3':"Hariiiii.",
'D0BE5D2':"Hariihariharii.",
'D0BE7F3':"Qu'est-ce qu'il dit ?",
'D0BE80F':"Qu'est-ce qu'il veut dire ?",
'D0BE82D':"Quoi !? Tu peux aussi parler aux Koropokkuru ? C'est incroyable !",
'D0BE86A':"Hariririririiriii.",
'D0BE87E':"Harihariririiii.",
'D0BE891':"Il dit : Vous êtes des monstres ?",
'D0BE8F3':"Haririririiii !",
'D0BE917':"Il y aurait des monstres ! Et pas moins de huit !!!",
'D0BE9D1':"Alors, ces monstres terrifiants, c'étaient les rats toupies ?",
'D0BEA00':"Hariharihariiii.",
'D0BEA10':"Il dit : Pour des êtres aussi petits que nous, ce sont des monstres terrifiants.",
'D0BEA38':"Hariririririii !",
'D0BEA47':"Il nous remercie d'avoir chassé les monstres de cette île.",
'D0BEA63':"Hariririririiii !",
'D0BEA8C':"Qu'est-ce qui s'est passé !?",
'D0BEAA4':"<F8:0C02> ! Interroge-le sur la grotte des Koropokkuru du carnet de Papa.",
'D0BEAF0':"Il nous a donné un pouvoir mystérieux, on dirait. Merci, monsieur Koropokkuru.",
'D0BEB16':"D'accord. Hariririririiii !",
'D0BEB2E':"Il connaît une entrée vers la grotte souterraine. Il va nous y conduire.",
'D0BEB7A':"Oukikikiii.",
'D0BEBB5':"Hariririririiii !",
'D0BEBC5':"Hein ? Les Koropokkuru vont danser pour nous porter bonheur.",
'D0BEE01':"Hariharihariiiii ! Harii !",
'D0BEE58':"Hariiii !",
'D0BEE64':"Il dit que c'est dans ces herbes.",
'D0BEF6D':"C'est écrit en koropokkuru.",
'D0BEF82':"Des héros venus de l'île blanche, porteurs de la spirale d'or, chassèrent les monstres. La paix revint sur cette île.",
'D0BEFC5':"On dirait une légende.",
'D0BF02B':"Pour obtenir la spirale, descends sous terre. Entends les sons inaudibles, vois l'invisible et choisis ce qui n'est pas choisi.",
'D0BF06D':"Il y a quelque chose d'écrit.",
'D0BF082':"Qu'est-ce que ça veut dire ?",
'D0BF320':"C'est le troisième Oopart ?",
'D0BF332':"Oui, sans doute. Mais pourquoi Papa n'étudiait-il que des choses aussi bizarres ?",
'D0BF35D':"On l'essaie ?",
'D0BF3D7':"Laissez-moi souffler un peu.",
'D0BF3FF':"Allez, c'est parti !",
'D0BF6DB':"Gardien, aide-moi... Fais-moi sortir d'ici...",
'D0BF6F7':"Gardien ? Qu'est-ce que c'est ?",
'D0BF9B2':"On dirait un trou où encastrer quelque chose.",
'D0BFA33':"<F8:168A> est en place.",
'D0BFB4D':"J'explore la cité souterraine. Mais sans <F8:168A>, impossible d'entrer, apparemment. Cela servirait de clé.",
'D0BFDD6':"Pourquoi ne restez-vous pas tranquilles, comme les autres ?",
'D0BFDF6':"Apprenez à renoncer ! Ce monde déformé existe parce que les humains ont résisté !",
'D0BFE29':"Comptez-vous répéter la même erreur !?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch13.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0BE52E':'JP légende racontée au passé, pas prophétie au futur ; spirale d’or.',
'D0BE82D':'JP nom variable de Rain absent de l’anglais ; tutoiement conservé sans introduire une commande manquante.',
'D0BE891':'JP question complète : êtes-vous des monstres ? Anglais tronqué.',
'D0BE9D1':'グルリネズミ : rats toupies ; correspondance confirmée avec B030 Rat toupie, scène encore à vérifier.',
'D0BEAA4':'JP demande de poser une question au Koropokkuru, pas de consulter soi-même le carnet.',
'D0BEAF0':'JP pouvoir mystérieux reçu, pas annonce d’un enseignement futur.',
'D0BEBC5':'JP danse pour que de bonnes choses arrivent, sans prière explicite.',
'D0BEF82':'Même légende au passé que BE52E.',
'D0BF02B':'Énigme gardée littérale ; solution et objets de scène à vérifier.',
'D0BFA33':'JP annonce de placement accompli, pas impératif.',
'D0BFDF6':'JP monde déformé causé par la résistance humaine ; phrase anglaise obscure clarifiée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_koropokkuru.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
