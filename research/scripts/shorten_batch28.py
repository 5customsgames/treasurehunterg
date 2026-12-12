from pathlib import Path
f=Path('work/translate_dialogues28.py');s=f.read_text(encoding='utf-8');pairs={"Elle me disait d'aller à l'Arbre-Monde pour sauver le monde.":"Va à l'Arbre-Monde sauver le monde, disait-elle.","Je vois. À cause d'eux, l'Oiseau de fer a été pulvérisé et j'ai été gravement blessé.":"Ils ont brisé l'Oiseau de fer et m'ont bien blessé.","Aucune règle ne l'arrête. Un individu odieux et sans scrupules !":"Ni règles ni morale ! Un être odieux !","Ah ! Hello disait qu'il l'avait réparé !":"Hello dit l'avoir réparé !"}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
