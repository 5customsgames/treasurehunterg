from pathlib import Path
f=Path('work/translate_dialogues20.py');s=f.read_text(encoding='utf-8');pairs={'Quoi !? Monsieur Tortue parle aussi ?':'Quoi !? Tortue parle aussi ?',"Magnifique ! Bravo ! À présent, évitez les balles bondissantes ! C'est parti !":'Bravo ! Au jeu des balles bondissantes, maintenant !','Hihihi ! Quel plaisir de brûler cette ville !':"Hihihi ! J'ai brûlé la ville !",'Un tel objet tombé du ciel... Si ça nous tombait dessus, on serait morts...':'Tombé du ciel... Dessous, on serait morts !','Coâ-Coâ':'Croâ-Croâ','coâ-coâ':'croâ-croâ'}
for a,b in pairs.items():s=s.replace(a,b)
s='\n'.join(line for line in s.split('\n') if not line.startswith("'D0F35B7':"));f.write_text(s,encoding='utf-8')
