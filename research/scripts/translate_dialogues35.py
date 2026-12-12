import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D190C5B':"Lisez-en un peu à chaque étape du voyage, je pense.",
'D190C8B':"Tour du Démon, Koropokkuru, Herman, cité souterraine,",
'D190CB6':"pyramide, Stonehenge, Kulha : les sept lieux des Ooparts...",
'D190CD9':"Voilà ce qui est écrit.",
'D190CE3':"On a reçu <F8:1686>, mais à quoi ça sert ?",
'D190D0E':"Le point le plus proche est au nord du port de Gorgobina :",
'D190D2F':"la grotte d'Herman.",
'D190D3D':"Qu'est-ce que ce gribouillage en bas ?",
'D190D52':"Aimer ? Angelina ? Un prénom de femme. Il est écrit",
'D190D73':"qu'il faut crier.",
'D190D7C':"Papa n'a aucune retenue !",
'D190DAB':"D'après la carte du carnet, c'est la grotte d'Herman... Hein ?",
'D190DD3':"Qu'est-ce que ce gribouillage en bas ?",
'D190DE8':"Aimer ? Angelina ? Un prénom de femme. Il est écrit qu'il faut crier.",
'D190E11':"Pourquoi crier ?",
'D190E25':"Ça a peut-être un rapport avec l'écriture ancienne",
'D190E41':"sur la porte.",
'D190E4A':"Comme un Sésame, ouvre-toi, peut-être ?",
'D190E65':"Ce sont les mots pour ouvrir la porte !? Bien ! Je vais les crier !",
'D190EA2':"Retrouvons Rain et Ponga !",
'D190EC6':"C'est vrai, frérot !",
'D190EDD':"C'est bien la grotte d'Herman ?",
'D190EF2':"D'après la carte du carnet de Papa, oui, sans doute.",
'D190F11':"Que cache cette porte ?",
'D190F2B':"Le gribouillage sur la carte !",
'D190F4D':"Il disait de crier. Ces mots sont peut-être ceux gravés sur la porte !",
'D190F7D':"Comme un Sésame, ouvre-toi, peut-être ?",
'D190F98':"Oui ! Je vais crier !",
'D190FC0':"Papa écrit vraiment mal !",
'D190FD5':"Cette partie est illisible !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch35.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D190C5B':'JP lire peu à peu dans les lieux visités, pas nécessairement revenir sur ses pas.',
'D190C8B':'Nouvel ordre JP : tour, Koropokkuru, Herman, cité, pyramide, Stonehenge, Kulha. Noms courts pour conserver les cadres. Suite 190CB6.',
'D190CB6':'Suite de 190C8B ; source JP associée.',
'D190CE3':'JP objet déjà reçu, pas hypothèse d’une trouvaille future.',
'D190D0E':'JP point le plus proche au nord de Gorgobina, pas première étape au nord d’Oceania. Suite 190D2F.',
'D190D2F':'Suite de 190D0E ; source JP commune.',
'D190D52':'JP consigne de CRIER, pas personne qui pleurait en écrivant. Suite 190D73.',
'D190D73':'Suite de 190D52 ; source JP commune.',
'D190E11':'JP demande pourquoi crier, pas origine d’un bruit.',
'D190E25':'Phrase répartie avec 190E41.',
'D190E41':'Suite de 190E25 ; source JP commune.',
'D190E4A':'JP référence à Sésame, ouvre-toi, pas encouragement général à tenter sa chance.',
'D190EA2':'Noms Rain/Ponga écrits en toutes lettres par EN ; JP F8:0C02 et F8:0C03. Rétablissement dynamique à faire par exception source dédiée, hors des cinq cas F8:0C00.',
'D190F7D':'Même allusion à Sésame, ouvre-toi que 190E4A.',
'D190FC0':'JP mauvaise écriture du père, pas attribution à un autre auteur.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_carnet_herman.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
