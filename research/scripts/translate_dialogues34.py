import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D18FA2B':"Argh... À la cité souterraine...",
'D18FAEB':"Allez-y.",
'D18FCA1':"Toi ! Oui, toi !",
'D18FCD5':"Ne mens pas. Je sais tout !",
'D18FCEB':"Je suis J. <F8:0C00> ! On m'appelle l'homme rouge revenu de l'enfer !",
'D18FD59':"Rouge sang, ma couleur ! L'homme rouge immortel, c'est moi !",
'D18FD95':"Quoi !? Je vais te montrer mon pouvoir, baigné de la lumière de la Couronne noire !",
'D18FDD2':"Haaaaah !",
'D18FDED':"Un seul <F8:0C00> suffit ! Meurs !",
'D18FE27':"Qu'est-ce que c'était ?",
'D18FE33':"Samouraï-tortue, homme de l'enfer... On ne rencontre que des gens bizarres !",
'D18FE58':"Mais que se passe-t-il !?",
'D18FF07':"Pas très classe...",
'D1901F6':"Hohi-hohi-hohiii ! Voici <F8:04035E0170> Giv.",
'D19021E':"Le bonheur ne s'achète pas.",
'D19024B':"Hohi-hohi ! Je suis la poupée porte-bonheur. Enchanté !",
'D19037C':"Un livre !",
'D190389':"On lit : Ici, Sebia. Rouen à l'ouest. Au nord, la forêt d'Irato. Au-delà, Tania.",
'D190877':"C'est une statue de soins. Adresse-lui la parole.",
'D1908B1':"PV et SP restaurés !",
'D190A47':"C'est une statue de sauvegarde. Adresse-lui la parole.",
'D190A7E':"Sauvegarder ?",
'D190B53':"Il y a plein de choses écrites. Sept lieux cachant les mystères",
'D190B70':"des Anciens ?",
'D190B77':"Tour du Démon, Koropokkuru, cité souterraine, Herman,",
'D190BA2':"pyramide, Kulha, Stonehenge : les sept lieux des Ooparts.",
'D190BC5':"Ooparts ? C'est quoi ? Cette écriture est difficile à lire...",
'D190BF1':"Tour du Démon, Koropokkuru, cité souterraine, Herman,",
'D190C1C':"pyramide, Kulha, Stonehenge : les sept lieux des Ooparts.",
'D190C40':"C'est mal écrit ! Pas facile à lire !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch34.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D18FCEB':'JP J. suivi du nom du héros et homme revenu de l’enfer ; pas rallumeur des feux infernaux. F8:0C00 rétabli par signature exacte comme les trois dialogues précédents.',
'D18FDED':'JP un seul homme portant le nom du héros suffit ; F8:0C00 rétabli par signature source exacte.',
'D18FF07':'JP critique l’allure, pas compliment enthousiaste anglais.',
'D19024B':'JP poupée porte-bonheur Hohi-Hohi se présente, pas bonheur seulement auprès des autres poupées.',
'D19037C':'JP écrit/livre trouvé, pas carte.',
'D190B53':'JP sept lieux gardant les mystères antiques, pas sept clés matérielles. Suite 190B70.',
'D190B70':'Suite de 190B53 ; source JP commune.',
'D190B77':'Liste répartie avec 190BA2 ; Koropokkuru harmonisé et lieux conservés dans le même ordre. Noms courts de grottes employés pour tenir le cadre, sans changer les lieux cités.',
'D190BA2':'Suite de 190B77 ; source JP associée.',
'D190BF1':'Même liste de sept lieux que 190B77 ; suite 190C1C.',
'D190C1C':'Suite de 190BF1 ; source JP associée.',
'D190C40':'JP écriture sale difficile à lire, pas confirmation d’une première lecture exacte.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_double_rouge_livre.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
