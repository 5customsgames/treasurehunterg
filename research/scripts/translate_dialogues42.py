import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D19548D':"Fous ! Vous ne survivriez pas à une explosion en vol ! Mes inventions ratent toujours...",
'D1954C7':"Et je n'ai rien vérifié !",
'D1954E3':"Mais un échec reste un échec !",
'D195500':"Voler ? Quelle insouciance !",
'D195519':"Sans doute, mais...",
'D19552B':"Vous êtes encore plus fous que moi, on dirait !",
'D19555F':"Voilà comment ça s'installe !",
'D1956BB':"Et l'Oiseau de fer ? On l'abandonne ?",
'D1956D8':"Tu nous l'as toujours dit.",
'D1956FB':"On ne peut rien faire si l'on craint l'échec !",
'D19575A':"Le roi démon !",
'D19576B':"<F8:0C00> ! <F8:0C01> ! Voici le dernier Oopart.",
'D1957BB':"Partez au pays de l'Arbre-Monde. Les sept Ooparts sont les outils que les Anciens ont créés pour s'y rendre !",
'D1957EE':"Les sept Ooparts vous guideront vers l'Arbre-Monde !",
'D19580C':"Je vaincrai le roi démon. Vous, foncez vers l'Arbre-Monde !",
'D19582D':"Trouvez l'orbe libérateur à l'Arbre-Monde et délivrez les fées !",
'D19585E':"Pourquoi dire une évidence pareille ? Tu t'es cogné la tête ?",
'D19587F':"Partez, vite ! Volez !",
'D19589A':"Roi démooon !",
'D1958C7':"Du feu, dis-tu !? Grrr !",
'D19591E':"Mais il peut déjà voler, non ?",
'D195938':"Il est des nôtres, maintenant. Il volera, et nous volerons avec lui !",
'D195979':"Papa ? Tu viens aussi, hein !?",
'D195991':"Papa ! Je suis ton fils !",
'D1959AB':"Compris, Papa !",
'D1959EC':"Youpi ! On vole dans le ciel !",
'D195A5F':"Allons-y ! Le monde est plein d'aventures !",
'D195AA7':"Oukikiii !",
'D195B36':"CATASTROPHE ! CATASTROPHE !",
'D1962CE':"On s'est enfuis de justesse, mais l'appareil brûle trop pour voler !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch42.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D19548D':'Phrase répartie avec 1954C7 ; ses inventions échouent et l’appareil n’est pas encore vérifié.',
'D1954C7':'Suite de 19548D ; source JP commune.',
'D195500':'JP reproche l’insouciance du projet de vol, pas injonction de ne pas embarquer.',
'D19555F':'JP explique comment installer le dispositif, pas simple acceptation de partir.',
'D19582D':'Orbe libérateur cohérent avec F8A12, dénomination condensée de 解放球.',
'D195938':'JP Oiseau de fer devenu compagnon du groupe, personnification conservée.',
'D1962CE':'JP appareil en flammes ne pouvant voler, pas corps d’un personnage.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_depart_oiseau.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
