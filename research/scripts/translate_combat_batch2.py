import sys,json,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rows={35:'Reçu : <F8:18> !',36:'Youpi ! <F8:18> trouvé !',37:'Objet obtenu : <F8:18>.',38:'Ouki ! (<F8:18> obtenu)',39:'Trouvé : <F8:18>.',40:'Mais mes poches sont pleines !',41:'Eh non ! Mes poches sont pleines !',42:'Ah, mes poches sont pleines.',43:'Ouki ! (Poches pleines !)',65:'Le Protecteur brille !'}
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));by={e['id']:e for e in v['assets']}
spellslots=[16,17,18,20,21,22,23,24,26,27,29,30,31,32,33,34,35,36,37,38,39]
for i,slot in enumerate(spellslots,44):rows[i]='<F8:0E> apprend '+by[f'S{slot:03d}.name']['french']+'.'
rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for i,t in rows.items():
 e=by[f'C{i:03d}.message'];assert not e['french'];p.validate_asset(dict(e,french=t),rom,font)
shutil.copyfile(f,'work/projet_fr_before_combat_batch2.json')
for i,t in rows.items():
 e=by[f'C{i:03d}.message'];e.update(french=t,status='draft');e['note']+=' Brouillon confronté au japonais ; déclenchement réel à vérifier.'
 if i in range(44,65):e['note']+=' Nom du sort harmonisé avec la compétence française, indice source conservé.'
by['C042.message']['note']+=' JP inventaire plein, pas déjà assez anglais.'
by['C065.message']['note']+=' Protecteur harmonisé I068.'
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/combat_message_batch2.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');a=s.index("combat=next(e for e in project['assets']");b=s.index("assert base[0xe7d44]",a)
s=s[:a]+'''combat_project=copy.deepcopy(empty)
combat=next(e for e in combat_project['assets'] if e['id']=='C000.message')
combat['french']='<F8:0E> dort.'
combat_rom,_=p.build_project(base,combat_project)
assert expand(combat_rom,combat['offset'])==c.encode(combat['french'])
assert combat_rom[0x2f565:0x2f5e9]==base[0x2f565:0x2f5e9]
other=next(e for e in combat_project['assets'] if e['id']=='C035.message')
assert combat_rom[other['offset']:other['offset']+other['length']]==base[other['offset']:other['offset']+other['length']]
record('A French combat message preserves all 66 native pointers and an untranslated loot message')
'''+s[b:];f.write_text(s,encoding='utf-8');print(len(rows),'messages translated')

