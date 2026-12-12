import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D029F44': '  Monsieur Baleine, ça va ?', 'D029F5B': 'Ça va. Nous arrivons bientôt. Ne vous inquiétez pas.', 'D029F7E': "Allez ! À toute vitesse ! Vous m'avez appris à ne jamais renoncer !", 'D03CF5D': "Tu n'es pas une fée !?", 'D03CF76': "Le singe ! Non !!! C'est toi, la dernière fée !", 'D03CF9D': "Et la fille est le Gardien ! Vous m'avez dupé ! Quelle ruse !", 'D03CFC5': 'Jormungand serait donc revenu à la vie incomplet !?', 'D03D01E': 'Jormungand, renais ! Détruis ce vieux monde !', 'D03D587': 'Tu as entendu... cette voix ?', 'D03D59B': 'Votre monde est désormais voué à disparaître.', 'D03D5C6': 'Monde ! Monde nouveau ! Mon paradis ! Tu refuses donc de te montrer à moi ?', 'D03D5FA': 'Alors, Jormungand ! Réduis au moins ce vieux monde en poussière...', 'D05F599': 'Nous vivons à trois, maintenant. La vie est bien étrange.', 'D05F5CD': "Enfin entourée... Quel bonheur !", 'D05F619': "J'aimerais vivre avec vous, moi aussi... Snif...", 'D05F69A': "L'esprit de Papy habite peut-être cet arbre.", 'D05F811': 'Hips ! Avec cette mer déchaînée, mon commerce est fichu ! Bon sang !', 'D05F83B': 'La nuit, on entend un drôle de bruit : houuu... Ça vient de la mer.', 'D05F85C': "Dormez donc à l'auberge pour l'écouter. Ça donne la chair de poule !"}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch54.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D029F5B': 'JP bientôt arrivés donc rassure ; aucune affirmation blessure légère ni remerciements ajoutés.', 'D029F7E': 'JP vous m’avez appris à ne pas renoncer ; sens absent EN rétabli.', 'D03CF5D': 'JP fée, pas dernier Gardien. Inversion identité fée/Gardien essentielle.', 'D03CF76': 'JP Ponga dernière fée, pas Gardien.', 'D03CF9D': 'JP fille est Gardien et tromperie, pas sacrifice pour protéger dernier Gardien.', 'D03CFC5': 'JP Jormungand ressuscité incomplet, pas simple sceau pas totalement levé.', 'D03D5C6': 'JP apostrophe au monde/paradis qui refuse apparition, pas reproche aux héros de refuser paradis.', 'D03D5FA': 'JP 塵埃 poussière, glyphes37D塵37E埃 vus directement police ; pas condition arbitraire si ne peux avoir monde.', 'D05F599': 'JP vivent maintenant à trois, pas chance d’être vivants.', 'D05F619': 'JP voudrait vivre ensemble, pas prochaine aventure.', 'D05F69A': 'JP coeur/esprit Papy habite peut-être arbre, pas seulement souvenir.', 'D05F811': 'JP 商売 commerce ruiné avec mer agitée et ivresse, pas pénurie de toutes villes ;179商11F売 lus police.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_revelation_fee.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')








