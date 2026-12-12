from pathlib import Path
base=Path('work/translate_dialogues50.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1C7BB6':"Pitié, pardonnez-moi !",
'D1C7BDC':"Encore une chance !",
'D1F7880':"Vous seriez donc... ? Non, non. Inutile de nourrir de si faibles espoirs.",
'D1F78FF':"Une simple bonne femme ? Erreur ! Je pratique les arts du combat !",
'D1F7945':"Voyons si vous pouvez vaincre le monstre illusoire que je fais apparaître.",
'D1F79AD':"Bien. Voici votre récompense.",
'D1F79D2':"<F8:1697> endort. Profitez du sommeil pour attaquer !",
'D1F79F8':"Alors, vous ne passerez pas !",
'D1F7A70':"Meurs !",
'D1F7A93':"Ils ne fuiront pas ! Poursuis-les, Hraesvelgr !",
}
notes={
'D1F78FF':'JP pas une simple dame : pratiquante/ascète 修行者, pas étudiante ordinaire.',
'D1F7945':'JP combattre le monstre illusoire invoqué par la locutrice ; aucune demande de rapporter un fantôme.',
'D1F79D2':'JP effet de sommeil puis attaquer pendant sommeil ; EN peur de dormir écartée. Commande de nom conservée.',
'D1F7A93':'JP poursuit les fugitifs, nom Hraesvelgr harmonisé B101, pas Fossile.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch50','batch51').replace('dialogue_batch_seigneur_tenebres','dialogue_batch_epreuve_illusion')
Path('work/translate_dialogues51.py').write_text(base,encoding='utf-8')
