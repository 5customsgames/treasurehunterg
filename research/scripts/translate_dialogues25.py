import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0FBE33':"Allez, on rentre ! Décollage !",
'D0FBFF0':"Non, ça va. J'ai été heureux de vivre ces aventures avec vous.",
'D0FC01A':"En racontant nos aventures à quelqu'un, j'aurai sûrement l'air heureux.",
'D0FC06A':"Salut ! À bientôt ! Il faut absolument qu'on se revoie !",
'D0FC0A9':"Ne pleure plus.",
'D0FC0BA':"Le Dr Hello nous attend. Allez, on rentre !",
'D0FC0F2':"Mon coeur battait fort aussi !",
'D0FC112':"Tu pars ? Tu pars déjà ?",
'D0FC13B':"Tu dois vraiment partir ? Hein ? Vraiment ?",
'D0FC161':"Ne pars pas ! Vivons encore plein d'aventures ensemble ! Ne pars pas...",
'D0FC1C1':"Frérot...",
'D0FC20F':"Pardon d'avoir gardé ce secret si longtemps...",
'D0FC230':"Merci, <F8:0C00>, <F8:0C01>. Merci pour tous ces souvenirs d'aventure.",
'D0FC257':"Les amis... Adieu.",
'D0FC389':"Nous rentrons à l'Arbre-Monde. Merci pour tout.",
'D0FC3B2':"Adieu.",
'D0FC505':"Qu'y a-t-il ? Ne te remets pas à pleurer...",
'D0FC51E':"... Avec une telle explosion, même Papa...",
'D0FC545':"Allez, ne pleure pas éternellement. On y va !",
'D0FC56C':"Frérot...",
'D0FC57A':"Tu crois que Papa est mort ?",
'D0FD060':"Comment continuer, maintenant ?",
'D0FD30B':"Ou-ouaaah !",
'D0FD322':"Ouah ! Qu'est-ce qui se passe !?",
'D0FD339':"Tout va bien. Nous montons dans l'Arbre-Monde !",
'D0FD35B':"Oukikiii !",
'D0FD371':"Ouah ! Il est immense ! Quel arbre gigantesque ! Et on monte toujours plus haut !",
'D0FD3A2':"Pourquoi montons-nous ? <F8:0C02> !? C'est ton pouvoir ?",
'D0FD3C6':"Non... Ce n'est pas moi...",
'D0FD3E1':"Alors, qui est-ce ?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch25.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0FC01A':'JP aura l’air heureux en racontant leurs aventures, écho de la conversation sur le toit ; pas absence définitive de tristesse.',
'D0FC13B':'Noms JP de Rain et Ponga absents de l’anglais ; aucun marqueur variable supplémentaire introduit.',
'D0FC20F':'JP excuses pour avoir gardé un secret, pas affirmation de ne pouvoir aller plus loin.',
'D0FC257':'Noms JP des deux frères absents EN ; adresse collective sans variable supplémentaire.',
'D0FC57A':'JP demande si Papa est mort ; question explicite conservée.',
'D0FD339':'JP ascension de l’Arbre-Monde ; anglais affirme à tort qu’ils n’ont pas à monter.',
'D0FD3A2':'JP demande pourquoi ils montent et si Rain en est responsable ; vol non explicitement nommé.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_adieux_arbre.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
