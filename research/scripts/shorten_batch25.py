from pathlib import Path
f=Path('work/translate_dialogues25.py');s=f.read_text(encoding='utf-8');pairs={"Quand je raconterai à quelqu'un les aventures que nous avons vécues ensemble, j'aurai sûrement l'air heureux.":"En racontant nos aventures à quelqu'un, j'aurai sûrement l'air heureux.","Moi aussi, j'ai eu le coeur qui battait !":"Mon coeur battait fort aussi !","Nous retournons au pays de l'Arbre-Monde. Merci pour tout ce que vous avez fait.":"Nous rentrons à l'Arbre-Monde. Merci pour tout."}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
