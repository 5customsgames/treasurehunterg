from pathlib import Path
base=Path('work/translate_dialogues47.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1A770D':"Bon... nyanuit...",
'D1A7719':"Frérot, inutile de le dire si ça te fait rougir autant !",
'D1A7738':"J'espère ne pas faire de cauchemars...",
'D1A774D':"N'y pense pas. Endors-toi en pensant à quelque chose de joyeux.",
'D1A7768':"Oui, je vais essayer...",
'D1A7786':"Qu'y a-t-il ?",
'D1A77A8':"Oukikii ?",
'D1A77B2':"Héhé ! Juste pour t'appeler !",
'D1A77C3':"Idiot. Dors, maintenant.",
'D1A77D3':"Oukikiii !",
'D1A77F1':"Hé ! Hé !",
'D1A77FA':"Quoi ? Quoi ?",
'D1A7806':"Hé ! Hé ! Hé !",
'D1A7811':"Quoi ? Quoi ? Quoi ?",
'D1A7820':"Hé ! Hé ! Hé ! Hé ! Hé !",
'D1A782F':"Si tu n'as rien à dire, dors !",
'D1A7851':"<F8:0C02>... Tu es réveillée ?",
'D1A7867':"Frérot dort, hein ?",
'D1A7875':"Oui, on dirait.",
'D1A7883':"À propos de mon frère...",
'D1A7897':"Tu penses quoi de lui ?",
'D1A78A2':"C'est un bon grand frère.",
'D1A78B4':"Mmm... Euh... Comment dire...",
'D1A78CC':"Je crois que mon frère t'aime bien, <F8:0C02>.",
'D1A78F1':"C'est juste une impression.",
'D1A7900':"Pardon, oublie ça. Je vais dormir... Bonne nuit !",
}
notes={
'D1A770D':'おやすみにゅー : variante hésitante de la salutation inventée, enchaînée à la gêne de Red.',
'D1A7719':'JP Blue remarque que Red rougit, pas une leçon de prononciation.',
'D1A7738':'JP crainte d’un futur cauchemar, pas récit d’un cauchemar déjà survenu.',
'D1A77B2':'JP appelle pour rien, pas montrer quelque chose ; même phrase que 1A7619.',
'D1A7883':'Fragment JP à propos du frère ; question complétée par 1A7897.',
'D1A7900':'JP demande de laisser tomber/confession embarrassée ; pas oubli de devoir dormir ajouté en anglais.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch47','batch48').replace('dialogue_batch_bonnyanuit','dialogue_batch_confidences')
Path('work/translate_dialogues48.py').write_text(base,encoding='utf-8')
