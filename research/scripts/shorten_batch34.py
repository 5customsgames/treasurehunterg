from pathlib import Path
f=Path('work/translate_dialogues34.py');s=f.read_text(encoding='utf-8');pairs={"Le rouge est la couleur du sang, le sang est ma couleur ! Je suis l'homme rouge immortel !":"Rouge sang, ma couleur ! L'homme rouge immortel, c'est moi !","Mais l'argent ne fait pas le bonheur.":"Le bonheur ne s'achète pas.","La tour du Démon, la grotte des Koropokkuru, la cité souterraine, la grotte d'Herman,":"Tour du Démon, Koropokkuru, cité souterraine, Herman,",'la pyramide, la grotte de Kulha et Stonehenge. Sept lieux abritant les Ooparts...':'pyramide, Kulha, Stonehenge : les sept lieux des Ooparts.'}
for a,b in pairs.items():s=s.replace(a,b)
s=s.replace('Koropokkuru harmonisé et lieux conservés dans le même ordre.','Koropokkuru harmonisé et lieux conservés dans le même ordre. Noms courts de grottes employés pour tenir le cadre, sans changer les lieux cités.')
f.write_text(s,encoding='utf-8')
