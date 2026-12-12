import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'thg_project.py';s=f.read_text(encoding='utf-8');needle="    for event in range(0x300000):";assert 'short_curated=' not in s;s=s.replace(needle,"    roots_file=Path(__file__).with_name('dialog_source_roots.json')\n    short_curated=set(json.loads(roots_file.read_text(encoding='utf-8')).get('reviewed_short_offsets',[])) if roots_file.exists() else set()\n"+needle).replace('start not in short_observed)','start not in short_observed|short_curated)');f.write_text(s,encoding='utf-8')
f=r/'dialog_source_roots.json';d=json.loads(f.read_text(encoding='utf-8'));assert 0x194ace not in d['offsets'];d['offsets']=sorted(d['offsets']+[0x194ace]);d['reviewed_short_offsets']=[0x194ace];d['short_evidence']={'194ACE':'Three-byte FF stream after194A9B. Decodes again. and completes come again in preceding dialogue. Explicit manual source review, not emulator observation.'};f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rom=c.load_rom('work/roms/en.sfc')[1];x=next(x for x in p.candidates(rom) if x['offset']==0x194ace);x.update(french='une autre fois.',status='draft',note='Suite FF courte de 194A9B, autorisée après examen manuel explicite ; pas racine observée. Source JP commune à la réplique précédente.');p.validate_translation(x,rom,c.french_font(rom));f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));project['entries'].append(x);project['entries'].sort(key=lambda x:x['offset']);f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues39.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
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
'D19494F':"Quoi ! Les Frankenlapins ! Vous aussi !?",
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
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D193682':'JP robot détraqué, syntaxe et mots altérés (サンキュウ pour ケンキュウ notamment). Le français reste détraqué, pas ordre cohérent aux intrus inventé par EN.',
'D1937BD':'Même ordre de pauses natives que l’anglais ; cri puis chute/argh comme JP.',
'D19382C':'カメザムライ : Samouraï-tortue, pas référence anglaise Leonardo.',
'D1944D2':'Frankenours harmonisé avec B091, JP Frankenbear.',
'D19494F':'JP Frankenlapins (B073), pas robots-souris.',
'D1949F7':'JP doute sur expérience erronée puis diabolique, condensé au cadre d’une ligne.',
'D194A69':'JP demande au docteur de reprendre ses esprits, pas simple répétition de son titre.',
'D194A9B':'Suite courte FF194ACE extraite et traduite ; ne laisse pas come/again anglais au milieu du français.',
'D194B8F':'Carte Chatren harmonisé avec I131 ; nom JP absent des commandes EN lexicalisé.'}
'''+base[b:];base=base.replace('batch39','batch40').replace('dialogue_batch_atelier_gardes','dialogue_batch_robots_franken');Path('work/translate_dialogues40.py').write_text(base,encoding='utf-8')
