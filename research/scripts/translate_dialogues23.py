import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F8A99':"Avec <F8:1689>, vous pourrez faire voler l'Oiseau de fer.",
'D0F8AB8':"Vite ! Retournez à Stonehenge, puis au pays de l'Arbre-Monde.",
'D0F90A4':"Ah ! La dame de mes rêves !",
'D0F9104':"Ça gigote ! C'est quoi ?",
'D0F9118':"Ces êtres... Non, inutile de le savoir. Dans un lointain avenir, vous le découvrirez.",
'D0F914B':"Rabat-joie !",
'D0F919A':"Le tsunami de Hilhaide a changé le temps pour ses victimes.",
'D0F91C1':"Certains ont vieilli d'un coup. D'autres restent jeunes, quel que soit le temps écoulé.",
'D0F91E3':"D'autres encore auraient évolué jusqu'à prendre la forme des humains du futur...",
'D0F9236':"Une épée de feu en récompense ! Hiii !",
'D0F924D':"Hiii ! Voici une épée de feu !",
'D0F927E':"Sacs pleins ! Faites de la place et revenez ! Hiii !",
'D0F92B1':"Revenez plus tard ! Hiii !",
'D0F9300':"Alors, essayez de vaincre les monstres que j'ai créés ! Hiii !",
'D0F932D':"Hiii ! Hihiii !",
'D0F9347':"Je vous attends dans cette salle. Entrez donc.",
'D0F9367':"Hâtez-vous. Tout est prêt à Stonehenge.",
'D0F9C36':"Au secours ! Un monstre est entré chez moi ! Ma femme et mes enfants sont en danger !",
'D0F9C9B':"Aidez-moi, je vous en prie ! Ma maison est par ici.",
'D0F9D22':"Aidez monsieur Aguppa !",
'D0F9D4B':"Un monstre est chez Aguppa ! Aidez-le, je vous en prie !",
'D0F9D7D':"Un monstre ! Un monstre !",
'D0F9D99':"Là-bas ! C'est là-bas !",
'D0F9DB7':"Les monstres ont tué tout le monde...",
'D0F9DDB':"Un monstre a tué ma grand-mère, dans cette ville...",
'D0F9E14':"Il fait tout noir !",
'D0F9E20':"Bizarre... Cette présence...",
'D0F9E3C':"C'est si calme... Ça me donne sommeil...",
'D0F9E6E':"Il n'y a pas de monstre ici !",
'D0F9E82':"J'ai sommeeeil...",
'D0F9F10':"Ça ne s'ouvre pas. Que se passe-t-il ?",
'D0F9F23':"On fait la sieste ?",
'D0F9F37':"Ce n'est pas le moment, je crois.",
'D0FA0C0':"Zut ! On s'est fait piéger !",
'D0FA0D2':"On va mourir noyés !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch23.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F8AB8':'JP demande de retourner à Stonehenge puis à l’Arbre-Monde ; aucun transport personnel promis.',
'D0F90A4':'JP reconnaît la dame des rêves, sans demander à son frère de l’interroger.',
'D0F91C1':'JP certains vieillissent soudain, d’autres demeurent jeunes ; anglais dilue le phénomène.',
'D0F91E3':'JP évolution vers la forme humaine du futur, pas modèle prédéterminé propre à chaque vie.',
'D0F9236':'Nom épée de feu harmonisé avec I010, jeu11. Hennissement conservé ; variable JP absente EN.',
'D0F9300':'JP défi de vaincre les monstres créés par le locuteur, pas recherche d’une invention anti-monstres.',
'D0F9347':'JP attente dans la salle et invitation à entrer, pas invitation à s’installer pour attendre.',
'D0F9E6E':'JP absence de monstres, pas exclusion de leur responsabilité.',
'D0F9F23':'JP proposition de sieste, pas simple déclaration de s’endormir.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_temps_piege.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
