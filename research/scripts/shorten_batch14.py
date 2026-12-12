from pathlib import Path
f=Path('work/translate_dialogues14.py');s=f.read_text(encoding='utf-8');pairs={'Il est écrit : Toi qui possèdes la sagesse, avance vers la salle du cristal.':'On lit : Sage, avance vers la salle du cristal.',"J'ai dit Rarakyû ! Zut, tu m'as fait perdre le fil !":"Rarakyû ! Tu m'as coupée !","Espèce de... Tu m'ignores pour dormir !?":"Tu dors pendant que je parle !?","Moi, c'est <F8:0C01> ! Et toi, la fille qui pue ?":"Moi, <F8:0C01> ! Et toi, qui pues ?"}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
