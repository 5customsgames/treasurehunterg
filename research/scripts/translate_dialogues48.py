import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D1A770D': 'Bon... nyanuit...', 'D1A7719': 'Frérot, inutile de le dire si ça te fait rougir autant !', 'D1A7738': "J'espère ne pas faire de cauchemars...", 'D1A774D': "N'y pense pas. Endors-toi en pensant à quelque chose de joyeux.", 'D1A7768': 'Oui, je vais essayer...', 'D1A7786': "Qu'y a-t-il ?", 'D1A77A8': 'Oukikii ?', 'D1A77B2': "Héhé ! Juste pour t'appeler !", 'D1A77C3': 'Idiot. Dors, maintenant.', 'D1A77D3': 'Oukikiii !', 'D1A77F1': 'Hé ! Hé !', 'D1A77FA': 'Quoi ? Quoi ?', 'D1A7806': 'Hé ! Hé ! Hé !', 'D1A7811': 'Quoi ? Quoi ? Quoi ?', 'D1A7820': 'Hé ! Hé ! Hé ! Hé ! Hé !', 'D1A782F': "Si tu n'as rien à dire, dors !", 'D1A7851': '<F8:0C02>... Tu es réveillée ?', 'D1A7867': 'Frérot dort, hein ?', 'D1A7875': 'Oui, on dirait.', 'D1A7883': 'À propos de mon frère...', 'D1A7897': 'Tu penses quoi de lui ?', 'D1A78A2': "C'est un bon grand frère.", 'D1A78B4': 'Mmm... Euh... Comment dire...', 'D1A78CC': "Je crois que mon frère t'aime bien, <F8:0C02>.", 'D1A78F1': "C'est juste une impression.", 'D1A7900': 'Pardon, oublie ça. Je vais dormir... Bonne nuit !'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch48.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D1A770D': 'おやすみにゅー : variante hésitante de la salutation inventée, enchaînée à la gêne de Red.', 'D1A7719': 'JP Blue remarque que Red rougit, pas une leçon de prononciation.', 'D1A7738': 'JP crainte d’un futur cauchemar, pas récit d’un cauchemar déjà survenu.', 'D1A77B2': 'JP appelle pour rien, pas montrer quelque chose ; même phrase que 1A7619.', 'D1A7883': 'Fragment JP à propos du frère ; question complétée par 1A7897.', 'D1A7900': 'JP demande de laisser tomber/confession embarrassée ; pas oubli de devoir dormir ajouté en anglais.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_confidences.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')



