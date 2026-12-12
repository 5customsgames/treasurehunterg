import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D10FF73':"J'ai vu un oiseau d'os dans le ciel du nord. Un oiseau démoniaque, apparu avec les monstres.",
'D10FFB4':"Devenu oiseau, je vaincrai ce démon ! Je ne délire pas !",
'D155181':"Ma rancoeur erre sans repos ! Je dois vous vaincre !",
'D1551AE':"Mon âme vous voue à la mort !",
'D15622A':"Roi démon ! Roi démon !",
'D156240':"Mon coeur et mon âme à vous !",
'D1598D3':"Des Gardiens ?",
'D1598F2':"Peu m'importent ces êtres ! Les fées ! Amenez-moi les fées !",
'D159927':"Les fées et les Gardiens semblent explorer les ruines antiques.",
'D15995B':"Oui. Des créatures inférieures qui ne font que protéger les fées.",
'D15997D':"Au pays de l'Arbre-Monde, chacune des six fées est suivie d'un Gardien",
'D1599AA':"qui la protège.",
'D1599CC':"Oui. À vos ordres.",
'D159CEE':"Les êtres terrestres aiment donc s'agiter en vain.",
'D159D0A':"Et la dernière fée vient à moi d'elle-même...",
'D159D37':"La dernière fée ?",
'D159D45':"Tu nies encore ? Peu importe.",
'D159D72':"Serpent-Monde Jormungand ! Ton réveil est enfin venu !",
'D159D98':"Scellement !!",
'D159DBA':"<F8:0C02>, dis-tu ? Quelle ruse ! Montre donc ta véritable nature.",
'D159DE4':"Seules les fées montent dans l'Arbre-Monde. Non ?",
'D159E12':"Les six fées scellées, les ténèbres règnent ! Debout, Serpent-Monde Jormungand !",
'D159EC8':"Mais vous ne verrez pas le monde périr...",
'D159EE7':"Car je vous anéantirai avant !",
'D159F30':"Ooooooooh !",
'D159F44':"Entendez-vous ma voix !? Cadavres putréfiés !",
'D159F6C':"Venez des ténèbres à moi ! Je vous offrirai mon amour !",
'D15A9F1':"Roi démon ! Votre amour !",
'D15AA1F':"Ouaaais ! Attendez-nous, maître Hel !",
'D15AA56':"Maître Hel, cette fois, vous allez écraser ces petits, n'est-ce pas !?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch31.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D155181':'JP esprit rancunier qui ne trouvera pas le repos avant de vaincre les héros, pas arrivée des ténèbres éternelles.',
'D1551AE':'JP malédiction personnelle par son âme, pas retour d’un tiers. Condensée au cadre d’une ligne.',
'D15622A':'JP répète roi démon, pas demande de secours explicite.',
'D156240':'JP offre coeur et âme au roi démon même après la mort ; coeur/âme condensés au cadre d’une ligne.',
'D1598F2':'JP réclame qu’on amène les fées, pas ordre de conserver leur sceau.',
'D15995B':'JP Gardiens considérés comme créatures inférieures qui protègent les fées ; anglais inverse le rapport.',
'D15997D':'JP chaque fée possède son Gardien ; elles ne deviennent pas elles-mêmes des Gardiens. Suite 1599AA.',
'D1599AA':'Suite de 15997D ; source JP commune.',
'D159CEE':'JP efforts vains des terrestres, pas faiblesse humaine de l’amour.',
'D159DE4':'JP seules les fées peuvent monter dans l’Arbre-Monde, pas puissance croissante du Serpent-Monde.',
'D159E12':'JP six fées scellées, pas six Gardiens.',
'D159EC8':'JP ne verront PAS la fin du monde, car tués avant ; sens contraire de l’anglais.',
'D159F44':'JP appelle des cadavres putréfiés, pas simplement de loyaux serviteurs.',
'D15AA56':'JP s’adresse à Hel qui écrasera les petits, pas promesse personnelle de ne pas échouer.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_roi_demon.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
