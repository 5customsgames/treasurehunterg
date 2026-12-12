from pathlib import Path
f=Path('work/translate_dialogues21.py');s=f.read_text(encoding='utf-8');pairs={'Elle qui tournait depuis si longtemps...':'Après tant et tant de temps...','Papi, attends ! Je vais chercher un médecin !':'Papi ! Je vais quérir un médecin !',"L'horloge de Papi continuera de tourner... Dans nos coeurs... Pour toujours...":"L'horloge de Papi vivra toujours... Dans nos coeurs...",'Bienvenue, <F8:0C00>, <F8:0C01>, <F8:0C02> et <F8:0C03>. Soyez tous les bienvenus.':'Bienvenue, <F8:0C00>, <F8:0C01>, <F8:0C02> et <F8:0C03>.'}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
