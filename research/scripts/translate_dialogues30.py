import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D10F978':"On aime l'aventure, voilà !",
'D10F991':"On y va ?",
'D10F9E0':"Il n'y a personne.",
'D10F9F0':"Peut-être bien...",
'D10FA14':"<F8:0C00>, j'ai rêvé que Papa revenait à la maison.",
'D10FA81':"Va savoir !",
'D10FA90':"Tout le monde tomberait !",
'D10FAA8':"Ah oui...",
'D10FACC':"Alors, <F8:0C00>... On fait quoi ?",
'D10FADF':"Que veux-tu dire ?",
'D10FAF5':"Oui ! J'adore ça !",
'D10FB81':"Gahahaha ! En réalité, tu es amoureuse de moi !",
'D10FBA1':"Chauve !? Je ne suis pas chauve !",
'D10FBD3':"Pas le temps de se chamailler ! Mes blessures sont enfin guéries. Préparons la prochaine aventure !",
'D10FC15':"Gahahaha ! Sais-tu ce qui se trouve très, très loin sous nos pieds ?",
'D10FC4B':"Un autre monde ! Imagine la terre comme une grande planche...",
'D10FC78':"Si notre monde est au-dessus, un autre, inimaginable, s'étend en dessous !",
'D10FCBE':"Il y a l'attraction terrestre !",
'D10FCE0':"Notre aventure a déréglé l'attraction ! C'est le chaos dans le monde du dessous !",
'D10FD27':"Je vais y rétablir l'ordre !",
'D10FD43':"Gahahaha ! Exactement !",
'D10FD5E':"Bien ! Préparons cette aventure !",
'D10FDB8':"C'était moi !",
'D10FDE4':"Raté... Je l'ai sauvé pour recevoir les compliments de <F8:0C02>, pourtant !",
'D10FE1C':"Qui !? Un vieux chauve comme toi, ce n'est pas mon genre !",
'D10FE52':"Aïe ! Ça fait mal !",
'D10FE6F':"Et prendre les trésors au passage, n'est-ce pas ?",
'D10FE94':"Bon, <F8:0C02> n'est pas là. Je rentre. Rembourse-moi vite ce service !",
'D10FF00':"L'oiseau Shonen ! Avec <F8:1689>, je briserai ma coquille et volerai !",
'D10FF37':"Je ne délire pas : Stonehenge mène au monde légendaire. Mais comment l'atteindre ?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch30.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D10FA14':'JP rêve du retour de Papa, pas rêve du père à accomplir. Variable EN du héros conservée en adresse.',
'D10FC15':'JP question sur ce qui se trouve très loin sous terre, pas simple projet d’inspection.',
'D10FCE0':'JP leur aventure a déréglé l’attraction et plongé le monde inférieur dans le chaos ; pas hypothèse vague sur une gravité différente.',
'D10FD27':'JP part rétablir l’ordre, pas espoir conditionnel de pouvoir aider.',
'D10FDE4':'JP sauvetage pour être complimentée par Rain, pas sauvetage parce que Rain apprécie le père.',
'D10FE52':'JP protestation de douleur, aucune remarque sur un chapeau.',
'D10FF00':'JP se présente comme un oiseau et projette de briser sa coquille pour voler ; pas découverte déjà accomplie de la plume.',
'D10FF37':'JP reste à trouver le moyen d’atteindre la porte du monde légendaire, détail manquant en anglais.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_monde_dessous.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
