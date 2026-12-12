import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D017929': 'Ne poussez pas comme ça !', 'D017980': 'Merci beaucoup !', 'D02939F': 'Ça marche ! Je me sens plutôt bien !', 'D0293C8': '  Vous allez bien ?', 'D0293DE': "Oui, ça va. Ce remède est incroyable ! Je n'ai plus mal du tout !", 'D02940F': 'Je vais souffler...', 'D029440': 'Je vais souffler. Attention !', 'D0294A4': "L'air est froid. Mon souffle sort sous forme de vapeur !", 'D0294D2': 'Nager dans cette belle et vaste mer... Quel bonheur !', 'D0294FD': '  Dis, pourquoi tu sais parler comme les humains ?', 'D029524': "C'est très ancien. Mon grand-père le tenait déjà de son grand-père.", 'D029554': "Des humains sur notre dos ont porté la Statuette d'or sur une île pour mettre fin à un conflit.", 'D029598': "Au retour, la mer s'est soudain fendue en deux ! Engloutis dans la faille...", 'D0295D8': 'ils se sont évanouis. À leur réveil, ils comprenaient et parlaient la langue des humains.', 'D029603': "J'ignore pourquoi. Mais je sens que vous pourrez résoudre ce mystère.", 'D029644': '  I-il y a quelque chose !', 'D0296A8': "  Qu'y a-t-il ?", 'D0296C0': '  Ouin... Je me sens mal...', 'D0296DF': '  Le mal de mer ?', 'D0296F4': "  Le mal de baleine ! On est sur une baleine... Beurk !"}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch52.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D017929': 'JP おさないで ne poussez pas ; EN jeu sur childish ne correspond pas au contexte.', 'D02939F': 'Pause F8:1A3C japonaise absente du cadre anglais ; flux anglais conservé.', 'D0294A4': 'JP explique souffle en vapeur à cause air froid, pas simple observation du froid.', 'D029554': 'JP ラセンの像 statuette spirale, harmonisée Statuette d’or I132 plutôt que item vague anglais.', 'D029598': 'Phrase JP mer fendue/évanouissement répartie avec0295D8 selon cadres anglais.', 'D0295D8': 'Suite029598 ; JP acquiert compréhension ET parole humaines.', 'D0296A8': 'JP nom Blue absent du cadre anglais : aucune commande réintroduite sans preuve native dédiée.', 'D0296F4': 'JP jeu 船酔い/クジラよい : mal de mer/mal de baleine, pas seulement trajet difficile.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_baleine.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')





