import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0EF7BD':"Bien, j'ai compris. Voici la récompense promise. Prenez-la !",
'D0EF7F8':"Je vois. Alors vous devez mourir !",
'D0EF85B':"Nous ne pouvons vous laisser en vie !",
'D0EF93A':"Résignez-vous !",
'D0EFA66':"Dr Hello !!",
'D0EFA85':"Ouah ! Encore un !",
'D0EFAB6':"On n'a pas le temps pour ça !",
'D0EFB1A':"Hum, hum, hum...",
'D0EFB28':"Psst, psst, psst...",
'D0EFB53':"Nooon ! Appelez-moi Dr Hello, le dernier savant fou du monde !",
'D0EFB99':"On dirait bien. Montez vite !",
'D0EFBC2':"Machine-taupe ! En avaaant !",
'D0EFBE3':"Oui, les lumières sont cassées ! Mais la machine-taupe fonctionne encore.",
'D0EFC17':"C'est l'essentiel !",
'D0EFC27':"Tout va bien, puisqu'elle roule ! Surtout, j'ai découvert où se trouve votre père !",
'D0EFC68':"Je l'ai vu dans mon urne d'observation !",
'D0EFC86':"Vous regarderez à l'arrivée !",
'D0EFC95':"Mais non ! Nous arriverons à bon port !",
'D0EFCCF':"Montez !",
'D0EFD04':"J'ai trouvééé !",
'D0EFDEF':"Allume la lumière ! Le noir me fait peur !",
'D0EFE16':"Ç-ça secoue",
'D0EFE20':"b-beaucoup trop !",
'D0EFE2F':"V-vraiment !?",
'D0EFE44':"À ce rythme-là, elle va casser avant qu'on arrive !",
'D0EFFB9':"Je vois la forêt... Il y a plein de soldats.",
'D0F0586':"Je retourne à Babel pour mes grandes recherches. Si j'invente une merveille,",
'D0F05B3':"je vous la montrerai !",
'D0F05BE':"Alors, à la prochaine fois !",
'D0F05DA':"Adieu !",
'D0F06D8':"Oui, entrez donc !",
'D0F09F3':"C'est quoi, cette voix ?",
'D0F0A68':"Mmm... J'ai peur... J'ai peur... Mmm... Zzz...",
'D0F0AE7':"Hein ? Quoi, <F8:0C00> ?",
'D0F0E9F':"J'avais oublié comme le ciel est beau, la nuit.",
'D0F0EC3':"Petit, quand Papa me grondait,",
'D0F0EDE':"je montais souvent sur le toit.",
'D0F0EEB':"Pour regarder le ciel",
'D0F0EFA':"la nuit, comme maintenant ?",
'D0F0F0D':"Pas vraiment. Papa montait aussi. En lui échappant,",
'D0F0F31':"il m'arrivait de tomber.",
'D0F0F48':"Tu tombais !?",
'D0F0F5A':"Plus d'une fois !",
'D0F0F6A':"À l'époque, Papa me frappait souvent.",
'D0F0F8C':"À chaque bêtise, j'y avais droit.",
'D0F0F9B':"Tu aimes beaucoup ton père, <F8:0C00>, n'est-ce pas ?",
'D0F0FBA':"Hein ? Pourquoi tu dis ça !?",
'D0F0FCF':"Tu as l'air si heureux quand tu parles de lui.",
'D0F0FF8':"Ah bon ? Pourtant,",
'D0F1007':"il me donne du fil à retordre.",
'D0F103B':"Ne me déteste pas, d'accord ? Quelle que soit ma nature...",
'D0F105F':"Hein ? Que veux-tu dire ?",
'D0F1076':"Non, ce n'est rien. N'y pense plus.",
'D0F1094':"Pardon. C'était bizarre de dire ça.",
'D0F10C8':"Serait-ce la sirène",
'D0F10D3':"du phare ?",
'D0F10DE':"On dirait un dinosaure qui crie... Sa voix paraît si triste.",
'D0F1114':"Comme un enfant perdu qui appelle quelqu'un...",
'D0F12C6':"Alors... Monsieur Baleine...",
'D0F12E2':"<F8:0C02>, qu'est-ce qu'il y a ?",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch17.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0EFAB6':'JP urgence, pas accusation de folie.',
'D0EFBE3':'Première partie de la phrase continuée en EFC17.',
'D0EFC17':'Suite de EFBE3 ; source JP commune.',
'D0EFC68':'JP découverte grâce à l’urne d’observation existante, pas invention pour voyeurs. Suite EFC86.',
'D0EFC86':'Suite de EFC68 ; source JP commune.',
'D0EFE16':'Phrase répartie avec EFE20.',
'D0EFE20':'Suite de EFE16 ; source JP commune.',
'D0F0586':'Promesse de montrer une invention remarquable, pas nécessairement utile au groupe. Suite F05B3.',
'D0F05B3':'Suite de F0586 ; source JP commune.',
'D0F0EC3':'Phrase répartie avec F0EDE.',
'D0F0EDE':'Suite de F0EC3 ; source JP commune.',
'D0F0EEB':'Question répartie avec F0EFA.',
'D0F0EFA':'Suite de F0EEB ; source JP commune.',
'D0F0F0D':'JP souvenirs de fuite sur le toit et de chute ; suite F0F31.',
'D0F0F31':'Suite de F0F0D ; source JP commune.',
'D0F0F6A':'JP coups du père conservés ; suite F0F8C.',
'D0F0F8C':'Suite de F0F6A ; source JP commune.',
'D0F0FF8':'JP père qui donne du fil à retordre ; aucune affirmation qu’il ne fait jamais rien pour eux. Suite F1007.',
'D0F1007':'Suite de F0FF8 ; source JP commune.',
'D0F103B':'JP demande de ne pas la détester quelle que soit sa nature, ambiguïté conservée.',
'D0F10C8':'Question répartie avec F10D3.',
'D0F10D3':'Suite de F10C8 ; source JP commune.',
'D0F12C6':'クジラさん : monsieur Baleine, harmonisé aux scènes précédentes.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_toit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
