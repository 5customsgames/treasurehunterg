import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F869F':"Les distorsions du monde ?",
'D0F86AC':"C'était lorsque les monstres ressuscités par les ténèbres",
'D0F86C9':"nous ont attaqués.",
'D0F86D1':"Tu parles de la Grande Guerre ?",
'D0F86E4':"Certains l'appellent ainsi. La terre fut dévastée",
'D0F8709':"et les monstres tuèrent les gens.",
'D0F8710':"Nous, les Atlantes, savions maîtriser",
'D0F872E':"l'énergie de la terre.",
'D0F8735':"Stonehenge, les pyramides et les statues géantes nous permettaient",
'D0F8756':"d'animer les statues et faire voler des vaisseaux,",
'D0F875D':"et sceller les monstres.",
'D0F8774':"Mais nous avons modifié l'énergie terrestre",
'D0F8797':"trop vite et trop brutalement.",
'D0F879E':"Le phénomène de Hilhaide : une distorsion de l'espace.",
'D0F87CA':"L'espace se déchira. Les eaux montèrent. Jormungand s'éveilla",
'D0F87F8':"et l'assaut des monstres débuta.",
'D0F8810':"L'Atlante Noé avait prévu la catastrophe.",
'D0F882A':"Il alla en Oiseau de fer demander l'aide des fées à l'Arbre-Monde.",
'D0F884D':"Avec l'aide des Gardiens, six fées scellèrent",
'D0F8875':"le Serpent-Monde.",
'D0F887C':"Mais les distorsions de l'espace étaient déjà incontrôlables.",
'D0F889C':"Atlantis sombra dans une distorsion géante, tel un tsunami.",
'D0F88C2':"Des humains, mais aussi des bêtes, des plantes...",
'D0F88EA':"Tout fut emporté.",
'D0F88F1':"Ils se tordirent, se déformèrent et fusionnèrent.",
'D0F8916':"Les êtres qui vivent ici sont nés de ces fusions.",
'D0F893D':"Elle raconte des choses trop compliquées !",
'D0F8958':"Pardon, <F8:0C01>. Prends cette Plume Völund.",
'D0F89A3':"Le roi démon veut réveiller le Serpent-Monde Jormungand.",
'D0F89CC':"Sur les six fées, cinq ont déjà été scellées.",
'D0F89F6':"Avant que la dernière fée ne soit scellée,",
'D0F8A12':"trouvez l'orbe libérateur à l'Arbre-Monde et sauvez les fées...",
'D0F8A3E':"Vous avez surmonté tant d'épreuves pour parvenir jusqu'ici.",
'D0F8A65':"Vous saurez sauver le monde",
'D0F8A88':"de cette nouvelle grande guerre...",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch22.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F86AC':'Phrase répartie avec F86C9 ; monstres au pluriel, pas seulement une bête.',
'D0F86C9':'Suite de F86AC ; source JP commune.',
'D0F8709':'Suite de F86E4 ; source JP commune.',
'D0F872E':'Suite de F8710 ; source JP commune.',
'D0F8756':'Suite de F8735 ; source JP commune.',
'D0F8797':'Suite de F8774 ; source JP commune. Changement excessivement rapide provoqué par les Atlantes, pas modification spontanée.',
'D0F87F8':'JP offensive générale des monstres, pas début de la Grande Guerre explicitement nommé ici.',
'D0F8810':'ノア : Noé, un Atlante ayant prévu la catastrophe, pas invention collective d’un plan de fuite.',
'D0F882A':'JP voyage pour demander de l’aide aux fées, pas s’installer chez les elfes.',
'D0F884D':'JP six fées aidées par les Gardiens ; anglais inverse ces rôles. Suite F8875.',
'D0F8875':'Suite de F884D ; source JP commune.',
'D0F88EA':'Suite de F88C2 ; source JP commune.',
'D0F88F1':'JP êtres vivants déformés et fusionnés, pas îles tournant autour d’un vide.',
'D0F8916':'JP habitants issus de ces fusions, pas formation du monde actuel.',
'D0F8958':'Nom Plume Völund harmonisé avec I136.',
'D0F89CC':'JP cinq fées scellées parmi six, pas cinq Gardiens.',
'D0F89F6':'JP consigne avant le scellement de la dernière fée, pas conséquence explicitement décrite. Suite F8A12.',
'D0F8A12':'解放球 : orbe de libération permettant de délivrer les fées ; pas recherche de la dernière fée.',
'D0F8A3E':'JP épreuves déjà surmontées, pas obstacles futurs.',
'D0F8A65':'JP confiance dans la capacité à sauver le monde, pas menace d’absence d’espoir. Suite F8A88.',
'D0F8A88':'Suite de F8A65 ; source JP commune.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_atlantis.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
