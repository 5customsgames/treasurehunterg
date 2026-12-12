import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
byid={x['id']:x for x in project['entries']+project['assets']}
names={94:'Fruit de lapin',95:'Fruit de casque',96:"Fruit d'épée",97:'Fruit de vie',98:"Fruit d'esquive",99:'Fruit dorsal',100:'Fruit explosif',101:'Fruit de vitesse'}
changes={f'I{i:03d}.name':s for i,s in names.items()}
changes.update({
'D0A19D9':"Gagnez-le vous-mêmes ! Apportez un Fruit d'épée, si possible.",
'D0A323A':"Les fruits améliorent vos capacités. Mangez-les dès que vous en trouvez.",
'D0A325F':"Mais évitez les fruits explosifs ! Ils sont dangereux à manger !",
'D0A44C4':"Le fruit que tu as enterré avec ton grand-père a germé ?",
'D0A45AA':"Le fruit d'épée qu'on a enterré avec Papi a fini par germer ?",
'D0A4735':"Le fruit planté avec Papi ! C'est devenu un arbre géant !",
'D0A7A23':"À l'ouest de Tania, frappez les bourgeons de la forêt. Ils cachent parfois de bons fruits !",
'D0A9420':"Dans la forêt, frappez les bourgeons ! Ils contiennent parfois de bons fruits.",
'D0AC349':"D'un arbre géant tombèrent trois fruits, devenus les vies du matin, du midi et de la nuit... Je n'y comprends rien.",
'D0AC456':"Encyclopédie des urnes. Posée, l'urne d'exil invoque un esprit qui emporte les gens proches.",
'D0AC4FD':"Une arme psychique : moins on a de PV, plus le croc est puissant. On peut aussi le lancer !",
'I113.description':"Un esprit déplace les êtres proches.",
})
errors=[]
for ident,text in changes.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font) if row['family']=='events' else text
 try:(p.validate_translation if row['family']=='events' else p.validate_asset)(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' | '+repr(row['french']))
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_fruit_terms.json')
for ident,text in changes.items():
 row=byid[ident];row['french']=p.wrap_dialogue(text,rom,font) if row['family']=='events' else text
 if ident.startswith('I') and ident.endswith('.name'):row['canonical_french']=text
 row['note']+=' Relecture des glyphes : 実 désigne les fruits spéciaux ; les graines ordinaires タネ restent distinctes. 精霊 signifie esprit, 精神性 psychique, sans sens divin ajouté.'
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(changes),'champs harmonisés ; graines ordinaires inchangées.')
