from pathlib import Path
f=Path('work/translate_dialogues24.py');s=f.read_text(encoding='utf-8');pairs={"Si tout ça pouvait lui faire éprouver un peu d'affection pour moi, j'en serais ravie.":"Si ça lui donnait de l'affection pour moi, j'en serais ravie.","<F8:0C02>, je t'aime ! <F8:16A7> !":"<F8:0C02>, je t'aime ! <F8:16A7>",'Elle est comme un vent capricieux...':'Un vrai vent capricieux...',"Une pression sur le bouton fixé à l'avant de l'Oiseau de fer, et hop ! Sauvegarde et soins ! Quelle machine !":"Une pression sur le bouton à l'avant de l'Oiseau de fer et hop : sauvegarde et soins !"}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
