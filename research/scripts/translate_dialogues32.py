import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D15AA95':"Selon les désirs du roi démon !",
'D15AAC2':"Mon âme pour votre amour !",
'D15AD59':"<F8:0C02> ! Ça va !?",
'D15AE64':"Oui. Mais il faut vite arrêter le Serpent-Monde !",
'D15AE85':"Retournons vite à la surface !",
'D15B067':"Je vais délivrer tous ceux qui sont enfermés dans les cristaux.",
'D15D4D7':"Qu'est-ce que c'était !?",
'D15D4EA':"Un souvenir du passé ?",
'D15D50A':"Que de choses bizarres !",
'D15D541':"Qu-quoi ? Qu'est-ce que c'est ?",
'D15D55D':"Un souvenir des fées nous est sans doute apparu.",
'D15D584':"Oui. C'était la Grande Guerre, apparemment.",
'D15D5D7':"Merci beaucoup. Je ne peux guère vous récompenser, mais reposez-vous chez moi.",
'D15D6AE':"Quoi ? Tu protestes !?",
'D15D6D3':"Ces gamins aussi, on va les rosser !",
'D15D74B':"C'est un fugitif ! On l'arrête et on l'emmène !",
'D15D78B':"S'en prendre à plusieurs contre un seul, c'est de la lâcheté !",
'D15D7D0':"Lâches !",
'D15D8FF':"Bravo, frérot !",
'D15D910':"Il faut prévenir Falua !",
'D15DA44':"Vous ! Vous n'avez pas vu un castrat dans les parages ?",
'D15DA60':"Un chanteur à la peau blanche. Il s'est enfui de la cour.",
'D15DA86':"Ah oui ! Je l'ai vu. Il n'est pas par ici, mais au sud.",
'D15DABB':"Bien, dépêchons-nous !",
'D15DB08':"Surveille ton langage ! Nous sommes soldats du roi !",
'D15DB7B':"Falua n'était pas par ici.",
'D15E183':"Attention ! Trop utiliser l'énergie terrestre détruirait l'équilibre de l'espace-temps !",
'D15E1D8':"Que faire, alors ? Nous laisser tuer par les monstres !?",
'D15E580':"Votre père ? Le blessé de l'auberge ? Il doit encore y être.",
'D15E5AD':"Shonen est bizarre. Il reste sur le toit à rêvasser.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch32.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D15D55D':'JP souvenirs détenus par les fées devenus visibles, pas nécessairement projection volontaire.',
'D15D6AE':'JP menace adressée à quelqu’un qui proteste, pas simple demande de répéter.',
'D15D6D3':'JP menace de rosser les gamins, pas remise d’une vieille clé.',
'D15D74B':'JP arrestation et emmener le fugitif, pas demande au public d’alerter.',
'D15D78B':'JP lâcheté de s’attaquer à plusieurs à une personne seule ; formulation rendue explicite.',
'D15DA44':'JP demande si les enfants ont vu un castrat dans les environs, pas question sur la découverte du lieu.',
'D15DB08':'JP injonction de surveiller son langage, pas rester en arrière.',
'D15DB7B':'JP Falua n’était PAS dans cette direction ; anglais affirme le contraire.',
'D15E1D8':'JP objection : faudrait-il se laisser tuer ? Pas question de savoir si les monstres sont morts.',
'D15E580':'JP pense que le père est encore à l’auberge, à l’inverse du départ annoncé en anglais.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_falua_soldats.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
