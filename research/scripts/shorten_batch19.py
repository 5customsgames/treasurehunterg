from pathlib import Path
f=Path('work/translate_dialogues19.py');s=f.read_text(encoding='utf-8');pairs={"On veut aller sur l'autre continent. Tu peux nous y emmener ?":"Emmène-nous sur l'autre continent, s'il te plaît.","Qu'y a-t-il ? Je me repose. Laissez-moi tranquille, je vous en prie.":"Je me repose. Laissez-moi tranquille, je vous prie.","Attends ! On revient après l'échange contre une Potion extrême !":"On échange ça et on te rapporte une Potion extrême !",'Mais pourquoi te mêles-tu de mes affaires ?':'Pourquoi tant de sollicitude ?',"Allez, tu ne veux vraiment pas essayer ?":"Allez, essaie, je t'en prie !"}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
