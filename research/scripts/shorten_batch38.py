from pathlib import Path
f=Path('work/translate_dialogues38.py');s=f.read_text(encoding='utf-8');pairs={"Oooh ! Que faire de ces fantasmes qui débordent sans jamais s'épuiser !?":"Oooh ! Que faire de ces fantasmes sans fin !?","Regardez dans l'urne d'observation !":"Regardez dans l'urne !","Il y a une urne d'observation ici aussi !?":"Une urne ici aussi !?","Bien sûr. L'urne d'observation est mon invention !":"Bien sûr ! J'ai inventé l'urne !"}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
s=Path('work/read_babel_verify.py').read_text();a=s.index('codes=[');b=s.index('\nout=',a);s=s[:a]+'codes=[0x387,0x265]'+s[b:];s=s.replace('babel_verify_kanji.png','greeting_kanji.png');Path('work/read_greeting.py').write_text(s)
