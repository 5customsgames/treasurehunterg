import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D193648':"Moi, je gêêêne les recherches du docteuuur !",
'D193682':"Moi, merci du docteur. De plus en plus debout. Je dérange ?",
'D193701':"<F8:0C00> ! Ta vie est à moi ! Vengeance pour mon père !",
'D19372C':"Hein ? Qu'est-ce que c'est ?",
'D193742':"Meurs avec dignité !",
'D19376E':"Oh ! Il n'y a rien sous mes pieds, on dirait ?",
'D1937BD':"O<F8:1A02>u<F8:1A02>a<F8:1A04>a<F8:1A04>a<F8:1A08>a<F8:1A08>a<F8:1A04>a<F8:1A02>a<F8:1A01>a<F8:1A01>a<F8:1A01>aaaaaaa<F8:1A05>a<F8:1A05>a<F8:1A14>argh !",
'D193810':"C'était qui, cette tortue ?",
'D19382C':"Appelons-le Samouraï-tortue !",
'D193849':"Samouraï-tortue ? Quel drôle de nom ! Enfin, allons-y.",
'D194471':"Zut ! Pourquoi !?",
'D1944D2':"Mon Frankenours se déchaîne !",
'D194520':"Arrêtez le Frankenours !",
'D194627':"Merci d'avoir arrêté Franken. Voici votre récompense.",
'D19464C':"Voici <F8:1682> de la maison du docteur à Akrass. De là, vous pouvez aller à la pyramide.",
'D194673':"Comment ?... Non. Vous comprendrez en allant à la maison d'Akrass.",
'D194697':"Revenez nous voir quand le docteur ira mieux.",
'D1946BE':"Le docteur se remettra bientôt.",
'D194926':"Comment a-t-on pu en arriver là ?",
'D19494F':"Frankenlapins ! Vous aussi !?",
'D194993':"Un échec ! Encore un échec... Mais, pourtant !",
'D1949B3':"On ne peut rien faire si l'on craint l'échec ! Mais, pourtant !",
'D1949F7':"Une erreur... Diabolique !?",
'D194A2A':"Laissez-moi seul... Pour un moment...",
'D194A69':"AH ! ENCORE UN ÉCHEC. DOCTEUR, REPRENEZ-VOUS !",
'D194A9B':"Pardon. Le docteur est abattu. Je vous raccompagne. Revenez",
'D194B8F':"Quoi !? Vous avez trouvé la Carte Chatren !?",
'D194BB7':"Mais on n'a rien dit !",
'D194BC7':"Hahaha ! J'ai tout vu dans l'urne !",
'D194BE1':"TOUT VU !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch40.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D193682':'JP robot détraqué, syntaxe et mots altérés (サンキュウ pour ケンキュウ notamment). Le français reste détraqué, pas ordre cohérent aux intrus inventé par EN.',
'D1937BD':'Même ordre de pauses natives que l’anglais ; cri puis chute/argh comme JP.',
'D19382C':'カメザムライ : Samouraï-tortue, pas référence anglaise Leonardo.',
'D1944D2':'Frankenours harmonisé avec B091, JP Frankenbear.',
'D19494F':'JP Frankenlapins (B073), pas robots-souris.',
'D1949F7':'JP doute sur expérience erronée puis diabolique, condensé au cadre d’une ligne.',
'D194A69':'JP demande au docteur de reprendre ses esprits, pas simple répétition de son titre.',
'D194A9B':'Suite courte FF194ACE extraite et traduite ; ne laisse pas come/again anglais au milieu du français.',
'D194B8F':'Carte Chatren harmonisé avec I131 ; nom JP absent des commandes EN lexicalisé.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_robots_franken.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
