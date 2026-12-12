from pathlib import Path
base=Path('work/translate_dialogues53.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D029F44':"  Monsieur Baleine, ça va ?",
'D029F5B':"Ça va. Nous arrivons bientôt. Ne vous inquiétez pas.",
'D029F7E':"Allez ! À toute vitesse ! Vous m'avez appris à ne jamais renoncer !",
'D03CF5D':"Tu n'es pas une fée !?",
'D03CF76':"Le singe ! Non !!! C'est toi, la dernière fée !",
'D03CF9D':"Et la fille est le Gardien ! Vous m'avez dupé ! Quelle ruse !",
'D03CFC5':"Jormungand serait donc revenu à la vie incomplet !?",
'D03D01E':"Jormungand, renais ! Détruis ce vieux monde !",
'D03D587':"Tu as entendu... cette voix ?",
'D03D59B':"Votre monde est désormais voué à disparaître.",
'D03D5C6':"Monde ! Monde nouveau ! Mon paradis ! Tu refuses donc de te montrer à moi ?",
'D03D5FA':"Alors, Jormungand ! Réduis au moins ce vieux monde en poussière...",
'D05F599':"Nous vivons à trois, maintenant. La vie est bien étrange.",
'D05F5CD':"C'est merveilleux de ne plus être seule...",
'D05F619':"J'aimerais vivre avec vous, moi aussi... Snif...",
'D05F69A':"L'esprit de Papy habite peut-être cet arbre.",
'D05F811':"Hips ! Avec cette mer déchaînée, mon commerce est fichu ! Bon sang !",
'D05F83B':"La nuit, on entend un drôle de bruit : houuu... Ça vient de la mer.",
'D05F85C':"Dormez donc à l'auberge pour l'écouter. Ça donne la chair de poule !",
}
notes={
'D029F5B':'JP bientôt arrivés donc rassure ; aucune affirmation blessure légère ni remerciements ajoutés.',
'D029F7E':'JP vous m’avez appris à ne pas renoncer ; sens absent EN rétabli.',
'D03CF5D':'JP fée, pas dernier Gardien. Inversion identité fée/Gardien essentielle.',
'D03CF76':'JP Ponga dernière fée, pas Gardien.',
'D03CF9D':'JP fille est Gardien et tromperie, pas sacrifice pour protéger dernier Gardien.',
'D03CFC5':'JP Jormungand ressuscité incomplet, pas simple sceau pas totalement levé.',
'D03D5C6':'JP apostrophe au monde/paradis qui refuse apparition, pas reproche aux héros de refuser paradis.',
'D03D5FA':'JP 塵埃 poussière, glyphes37D塵37E埃 vus directement police ; pas condition arbitraire si ne peux avoir monde.',
'D05F599':'JP vivent maintenant à trois, pas chance d’être vivants.',
'D05F619':'JP voudrait vivre ensemble, pas prochaine aventure.',
'D05F69A':'JP coeur/esprit Papy habite peut-être arbre, pas seulement souvenir.',
'D05F811':'JP 商売 commerce ruiné avec mer agitée et ivresse, pas pénurie de toutes villes ;179商11F売 lus police.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch53','batch54').replace('dialogue_batch_cristal_mer','dialogue_batch_revelation_fee')
Path('work/translate_dialogues54.py').write_text(base,encoding='utf-8')
