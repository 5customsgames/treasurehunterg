import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F12F1':"Allons dormir.",
'D0F1303':"Allons nous reposer à l'auberge.",
'D0F1316':"Oui, moi aussi, j'ai sommeil...",
'D0F144F':"Une voix...",
'D0F14BD':"C'est... le cri d'une baleine...",
'D0F14D6':"C'est sûrement monsieur Baleine qui pleure...",
'D0F152C':"S'il te plaît...",
'D0F153D':"C'est la Potion extrême de Galbani !",
'D0F155A':"Vous ne savez vraiment pas renoncer, vous autres !",
'D0F157B':"Vous avez gagné. Je vais l'essayer.",
'D0F158D':"Je n'avais encore jamais rencontré d'humains aussi obstinés que vous.",
'D0F15B3':"Je vais te l'appliquer.",
'D0F15C8':"Baleine utilise la Potion extrême.",
'D0F15E9':"Alors ?",
'D0F15F6':"La douleur s'est calmée.",
'D0F1611':"Youpi ! Hourra !",
'D0F1626':"Tant mieux.",
'D0F1633':"Vous montez ?",
'D0F1645':"Tu veux bien ?",
'D0F1652':"Bien sûr. Vous voulez aller sur l'autre continent, non ?",
'D0F1672':"Oui, mais...",
'D0F1680':"Il faut me dérouiller un peu. C'est de la rééducation, je ne peux pas nager vite !",
'D0F1866':"Bienvenue au Casino Grenouille, le royaume des rêves ! Mais les préparatifs ne sont pas terminés.",
'D0F1D86':"Pas de départ tant que la mer reste agitée. Il ne reste qu'à prier Goganba, dieu de la mer.",
'D0F1DAD':"Ô Goganba, entends-nous !",
'D0F1DB5':"Oh ! Ce ne serait pas le cristal de Goganba que tu portes !?",
'D0F1DD4':"Mais il est trop tard... Un terrible tsunami a envoyé tous les bateaux au fond.",
'D0F1DFF':"Un peu plus tôt, et mon Twin aurait été sauvé...",
'D0F1E2A':"Sans bateau, tout est fichu...",
'D0F1E3E':"Je vais construire un nouveau bateau et repartir !",
'D0F1E63':"Quoi !? On ne peut plus embarquer ?",
'D0F1E79':"Non. Tous les bateaux ont coulé.",
'D0F1EC2':"La mer semble calme ici, mais au large, elle est déchaînée. Ces derniers jours,",
'D0F1EF7':"elle a englouti bien des gens.",
'D0F1EFF':"Maudit cristal ! Depuis qu'il est tombé, la mer est devenue furieuse !",
'D0F1F28':"Tsunamis, bateaux engloutis, îles qui surgissent... Tout va de travers ! Que se passe-t-il !?",
'D0F1F69':"Ce port est récent. Personne n'habite ici depuis bien longtemps.",
'D0F1FAA':"La légende dit que Goganba vit dans la grotte d'Herman. Mais la porte ne s'ouvre pas.",
'D0F1FDA':"Les mots magiques pour l'ouvrir sont inscrits dessus. Mais c'est en écriture ancienne,",
'D0F1FFB':"impossible à déchiffrer.",
'D0F2003':"Un homme a déchiffré ces caractères, autrefois. Mais il est reparti à l'aventure",
'D0F203F':"vers d'autres contrées.",
'D0F2046':"Ce serait Papa !",
'D0F2055':"Il s'appelait G. Brown, je crois.",
'D0F2075':"C'est Papa ! Alors, il a peut-être noté quelque chose dans son carnet !",
'D0F209A':"Le cristal de Goganba ! Si seulement vous étiez venus avant que le tsunami engloutisse mon bateau...",
'D0F20D4':"Rouen est une ville ancienne. Ses maisons et ses rues ont un charme patiné par le temps.",
'D0F20F9':"J'aime beaucoup.",
'D0F2128':"Au mont Abnoba, des gens bizarres font des choses bizarres. C'est dangereux, paraît-il !",
'D0F2153':"Papa disait : Si seulement on avait le cristal de Goganba...",
'D0F2172':"Il appartiendrait au dieu qui apaise la mer.",
'D0F218E':"La grotte d'Herman ? Oui ! Elle se trouve au-delà de la forêt du nord.",
'D0F21B8':"La nuit, je me couche tout de suite. Sinon, j'entends les voix des fantômes faire hou-hou !",
'D0F21ED':"Cette voix m'a inspiré une belle histoire. Un jour, je l'écrirai. Tu la liras, promis ?",
'D0F2240':"C'est donc une chanson célèbre.",
'D0F2258':"Elle raconte l'aventure de deux frères, d'une fille et d'un singe. Elle donne du courage !",
'D0F229E':"Un voyageur cherchait la grenouille prodige. Un monstre lui a mordu la jambe. Depuis,",
'D0F22CE':"il séjourne ici. Le pauvre...",
'D0F22E5':"La nuit, j'entends des voix étranges. Il y a peut-être des fantômes...",
'D0F2311':"La nuit, une voix mystérieuse résonne dans toute la ville. Dormez au premier étage, vous l'entendrez bien.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch18.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F15B3':'JP appliquer/étaler le remède, pas aller le chercher.',
'D0F1680':'JP se dérouiller et rééducation, pas attendre de refroidir.',
'D0F1D86':'Phrase répartie avec F1DAD ; prière anglaise finale conservée comme continuation.',
'D0F1DAD':'Suite de F1D86 ; pas de source JP indépendante.',
'D0F1DFF':'JP bateau nommé ツィン, pas numéro deux ni éclairage du phare. Nom latin Twin provisoire à vérifier en scène.',
'D0F1EC2':'Phrase répartie avec F1EF7.',
'D0F1EF7':'Suite de F1EC2 ; source JP commune.',
'D0F1FDA':'Phrase répartie avec F1FFB.',
'D0F1FFB':'Suite de F1FDA ; source JP commune.',
'D0F2003':'JP ancien déchiffreur parti explorer d’autres contrées ; suite F203F.',
'D0F203F':'Suite de F2003 ; source JP commune.',
'D0F2055':'JP G. Brown, ordre du nom différent de Brown G anglais.',
'D0F209A':'Nom harmonisé avec cristal de Goganba I130, pas Oceania anglais.',
'D0F20D4':'JP ワビサビ : charme de l’ancien patiné ; suite F20F9.',
'D0F20F9':'Suite de F20D4 ; source JP commune.',
'D0F2258':'JP chanson et non simple histoire.',
'D0F229E':'JP jambe mordue par un monstre ; grenouille prodige I126. Suite F22CE.',
'D0F22CE':'Suite de F229E ; source JP commune.',
'D0F2311':'2階 devient premier étage en français.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_port.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
