import sys,json,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rows={
1:'<F8:0E> dort profondément.',2:'<F8:0E> fait des rêves délirants.',3:'<F8:0E> délire et perd la tête.',4:'<F8:0E> dort malgré la confusion.',5:'<F8:0E> rêve de délires confus.',
6:'Ces bottes massent les pieds !',7:'Ces picots font du bien ! Youpi !',8:'Quel bon massage des pieds !',9:'Ouki ! (Ça masse les pieds !)',10:'Odeur des bottes : confusion !',11:'Beurk ! Ça pue !',12:'Ça pue, ça pue !',13:'Ça... pue...',14:'Oukiii ! (Ça pue !)',
15:'Un niveau de plus !',16:'Youpi ! Un niveau de plus !',17:'Un niveau gagné !',18:'Oukiki ! (Niveau gagné !)',19:'Bien ! On a gagné !',20:'Youpi ! On a gagné !',21:'Oui ! On a réussi !',22:'Ouki ouki oukikiii !',
23:'EXP : +<F8:04022C1900> !',24:'PV récupérés : <F8:04022C1900> !',25:'Youpi ! EXP : +<F8:04022C1900> !',26:'En forme ! PV : +<F8:04022C1900> !',27:'EXP : +<F8:04022C1900>.',28:'Super ! PV : +<F8:04022C1900> !',29:'Ouki ! (EXP : +<F8:04022C1900>)',30:'Oukiii ! (PV : +<F8:04022C1900>)',31:'Me revoilà ! PV : <F8:04022C1900> !',32:'Youpi ! PV : <F8:04022C1900> !',33:'Un malaise... PV : +<F8:04022C1900>.',34:'Oukikiii ! (PV : +<F8:04022C1900> !)'}
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);by={e['id']:e for e in v['assets']}
for i,t in rows.items():
 e=by[f'C{i:03d}.message'];assert not e['french'];test=dict(e,french=t);p.validate_asset(test,rom,font)
shutil.copyfile(f,'work/projet_fr_before_combat_batch1.json')
for i,t in rows.items():
 e=by[f'C{i:03d}.message'];e.update(french=t,status='draft');e['note']+=' Brouillon confronté au japonais ; déclenchement et largeur numérique à vérifier en combat.'
by['C033.message']['note']+=' JP 気を失ってました : reprise après perte de connaissance, pas comme prévu anglais.'
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/combat_message_batch1.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8').replace("e['id']=='C001.message'","e['id']=='C035.message'").replace('and the next untranslated message','and an untranslated loot message');f.write_text(s,encoding='utf-8');print(len(rows),'messages translated')
