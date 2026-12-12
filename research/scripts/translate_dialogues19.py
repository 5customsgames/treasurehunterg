import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F2345':"La forêt de l'ouest s'appelle la forêt aux Chats. Des chats monstrueux y vivraient.",
'D0F2373':"Le beau temps met de bonne humeur !",
'D0F2399':"Mmm... Zzz... Zzz...",
'D0F23D9':"Sans monstres, je vends moins de potions. Mais enfin, rien ne vaut la paix !",
'D0F2456':"Je suis venu capturer la grenouille prodige. Mais je me suis blessé à la jambe. Je ne pourrai pas bouger",
'D0F247F':"pendant un moment.",
'D0F2487':"Son huile permet d'en préparer une extraordinaire. Mais avec cette jambe, impossible",
'D0F24B4':"d'aller en chercher.",
'D0F24BB':"La blessure de Baleine ? Bien sûr que je peux la soigner ! Avec l'huile de la grenouille prodige.",
'D0F24DF':"Cette grenouille vit dans la forêt de l'ouest. Mais les monstres y rôdent. Moi aussi, je me suis fait mordre la jambe !",
'D0F2527':"Oh ! La grenouille prodige ! Quelle surprise ! Tu me la donnes ?",
'D0F2579':"Merci, merci ! Je vais te donner une Potion extrême. Attends un peu.",
'D0F25C7':"Avec cette grenouille prodige, je vais faire fortune !",
'D0F2759':"Tadara, tadara... La voilà ! Tiens, prends-la.",
'D0F2778':"Mais ça pique ! C'est peut-être trop fort pour vous.",
'D0F292F':"La nuit, la sirène du phare fait hou-hou sur la baie.",
'D0F2950':"Quel vacarme ! Impossible de dormir ! Faites quelque chose !",
'D0F2970':"Vous connaissez Galbani, à côté ? Il voulait vous voir.",
'D0F2993':"Vous allez dans la forêt aux Chats ? Pardon, les murs sont minces. J'ai entendu votre conversation.",
'D0F29BC':"On dit que la forêt de l'ouest est terrifiante : fleurs mangeuses d'hommes, ânes qui parlent...",
'D0F29EF':"Cette auberge est si bon marché que je songe à m'y installer pour de bon.",
'D0F2A33':"Une île est apparue d'un coup. Alors, j'ai construit un pont.",
'D0F2A5A':"La forêt aux Chats !? Gare aux fleurs mangeuses d'hommes ! Une couche d'huile gluante vous protège.",
'D0F2A96':"Si ma grand-mère était encore en vie, elle pourrait vous en donner...",
'D0F2B7B':"Un séisme !?",
'D0F2B8A':"Cessez de vous agiter sur mon dos ! C'est gênant !",
'D0F2BB8':"Une baleine !?",
'D0F2BC1':"Ne vous agitez pas sur mon dos.",
'D0F2BD8':"Comment peux-tu parler ?",
'D0F2BED':"Ça, je ne vous le dirai pas !",
'D0F2C10':"J'ai sommeil. Allez donc ailleurs.",
'D0F2C31':"Emmène-nous sur l'autre continent, s'il te plaît.",
'D0F2C52':"J'y ai déjà emmené des gens, autrefois. Mais ma queue me fait mal. Je n'ai plus envie de nager.",
'D0F2C92':"Flotter tranquillement me suffit. Avec cette blessure à la queue, je n'ai pas envie de nager.",
'D0F2CCC':"Je me repose. Laissez-moi tranquille, je vous prie.",
'D0F2CFA':"On échange ça et on te rapporte une Potion extrême !",
'D0F2D15':"Pas la peine de revenir.",
'D0F2D27':"Encore ? Que voulez-vous ?",
'D0F2D3D':"Pardon d'insister...",
'D0F2D4B':"Tu peux le dire, tu insistes !",
'D0F2D60':"Mais on veut absolument atteindre l'autre continent.",
'D0F2D7C':"Tu as beau me dire ça...",
'D0F2D8D':"Tiens, une Potion extrême. Essaie-la, juste pour voir...",
'D0F2DA9':"Non. Je vais dormir. Ne me dérangez plus.",
'D0F2DD2':"Quelle insistance, vraiment...",
'D0F2DE7':"Tu pleures ?",
'D0F2DF4':"Mêle-toi de tes affaires.",
'D0F2E07':"Essaie cette Potion extrême.",
'D0F2E22':"Même sans nous emmener.",
'D0F2E34':"Pourquoi tant de sollicitude ?",
'D0F2E53':"Parce que tu pleures",
'D0F2E64':"d'envie de nager.",
'D0F2E6A':"Tu ne peux pas comprendre ce que je ressens...",
'D0F2E87':"Peut-être, mais...",
'D0F2E98':"Même avec un remède, je suis trop rouillé. Ça ne marchera pas.",
'D0F2EBD':"Sans essayer, impossible à savoir.",
'D0F2ED0':"Rentrez chez vous.",
'D0F2EE9':"Allez, essaie, je t'en prie !",
'D0F2F00':"... Rentrez chez vous.",
'D0F2F11':"D'accord, d'accord ! Je ne demande plus rien !",
'D0F2F2B':"Espèce de tête de mule !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch19.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F2345':'猫森 : forêt aux Chats ; harmoniser les autres occurrences de Neko Forest.',
'D0F2456':'Première partie de la phrase continuée en F247F.',
'D0F247F':'Suite de F2456 ; source JP commune.',
'D0F2487':'JP huile transformée en huile puissante ; suite F24B4.',
'D0F24B4':'Suite de F2487 ; source JP commune.',
'D0F2527':'JP demande si on donne la grenouille, pas seulement étonnement de sa taille.',
'D0F25C7':'JP projet de bénéfice commercial, pas ordre de chercher une grenouille.',
'D0F2970':'JP Galbani veut voir les héros, pas locuteur souhaitant rencontrer Galbani.',
'D0F2A96':'JP condition grand-mère encore vivante ; pas affirmation de survie.',
'D0F2CFA':'JP échange contre Potion extrême, pas simple recherche ; grenouille échangée dans les autres scènes.',
'D0F2E53':'JP pleure parce qu’il veut nager, pas parce qu’il ne le peut plus. Suite F2E64.',
'D0F2E64':'Suite de F2E53 ; source JP commune.',
'D0F2E98':'JP corps rouillé, métaphore de l’inactivité ; aucune maladie destructrice explicitement nommée.',
'D0F2F11':'Réplique répartie avec F2F2B.',
'D0F2F2B':'Suite de F2F11 ; source JP commune.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_baleine_refus.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
