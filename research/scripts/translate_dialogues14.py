import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0E8825':"Ces caractères, je peux les lire.",
'D0E8844':"Qu'est-ce que ça veut dire ?",
'D0E8855':"Je ne sais pas. Mais c'est ce qui est écrit.",
'D0E8875':"C'est ce qui est écrit.",
'D0E88B9':"On lit : Sage, avance vers la salle du cristal.",
'D0E899E':"Ce sont des caractères anciens. Je n'arrive pas à les lire.",
'D0E89BB':"Ce qui est écrit ici est sans doute la clé pour ouvrir cette porte.",
'D0E89E4':"Papa a réussi à déchiffrer ?",
'D0E8A28':"Je t'aime ! Je t'aime ! Ma belle, belle, belle Angelina !",
'D0E8A57':"Pas le choix ! C'est écrit qu'il faut le crier !",
'D0E8A7C':"Je t'aime ! Je t'aime ! Ma belle, belle, belle Angelina !!!",
'D0E8AB1':"C'est trop gênant !",
'D0E8B0C':"C'est ouvert !",
'D0E8B16':"Ces mots magiques servaient donc à déverrouiller la porte.",
'D0E8B50':"Ç-ça, des mots magiques ?",
'D0E8B64':"Pas trop gênant de crier ça sans arrêt ?",
'D0E8B83':"Je t'aime ! Je t'aime ! Ma belle, belle, belle <F8:0C02> !",
'D0E8BA5':"Frérot, tu es tout rouge !",
'D0E8F30':"Le deuxième Oopart ! On pourra calmer la mer avec ça ?",
'D0E8F52':"Retournons vite au port !",
'D0E9792':"Frérot, la pyramide n'est pas par là !",
'D0E97AE':"Frérot, revenons par le passage souterrain !",
'D0E9DEA':"Mes amis, quelle longue absence !",
'D0E9E01':"Dr Hello !",
'D0E9E0E':"Nooon ! Je suis le dernier savant fou du monde : le Dr Hello !",
'D0E9E48':"Ce n'est pas le moment de traîner ici ! On rentre !",
'D0E9EF4':"P-pourquoi a-t-on atterri si doucement ?",
'D0EA1F0':"Il est écrit : Tourne en rond.",
'D0EA20C':"Il est écrit : Tourne dans l'autre sens.",
'D0EA22F':"Il est écrit : Tourne encore.",
'D0EA24A':"Il est écrit : Bien.",
'D0EA262':"Il est écrit : Passe à travers moi.",
'D0EABB4':"Aïe ! J'ai mal aux fesses !",
'D0EABDC':"On l'a échappé belle !",
'D0EABF5':"Oukikiii !",
'D0EABFF':"Tu nous as sauvés !",
'D0EBF61':"Mouhahaha ! Je suis Dracul Rarakyû, au service du roi démon !",
'D0EBF88':"C'est qui, cette gamine ?",
'D0EBF9D':"Rarakyû ! Tu m'as coupée !",
'D0EBFC9':"Peu importe.",
'D0EBFD2':"Les monstres endormis seront ravis de voir leurs proies venir à eux !",
'D0EC003':"Jadis, quand les monstres apparurent en ces lieux, les Anciens construisirent cette pyramide.",
'D0EC06E':"Et la clé du sceau est le cercueil du roi qui repose ici.",
'D0EC099':"Tu dors pendant que je parle !?",
'D0EC0BE':"Toi aussi, tu dormais à poings fermés !",
'D0EC0D4':"Assez ! Monstres antiques plongés dans un profond sommeil !",
'D0EC0F5':"Je vais maintenant vous libérer ! Que commence la fête du mal et du sang !",
'D0EC652':"Qui es-tu ?",
'D0EC669':"Des monstres endormis ?",
'D0EC6C8':"Elle pue, cette fille !",
'D0EC6E1':"Moi, <F8:0C01> ! Et toi, qui pues ?",
'D0EC705':"Zzz... Zzz...",
'D0EC718':"Miaou... J'ai sommeil...",
'D0ECA62':"Vous avez vaincu les cocatrix qui venaient enfin de s'éveiller...",
'D0ECA8E':"Mais ce n'est pas fini ! La fête du mal et du sang n'est pas encore finie !",
'D0ECB12':"Ou-ouaaah ! Un t-t-tremblement de terre !!!",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch14.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0E97AE':'JP revenir par le passage souterrain, sans ennui ni retour chez soi ajoutés.',
'D0EA1F0':'JP tourner en rond, pas tourner légèrement en arrière.',
'D0EA20C':'JP sens inverse, pas tour complet.',
'D0EA262':'JP traverser le locuteur, pas lui demander de se pousser.',
'D0EBF61':'ドラクル・ララキュー : Dracul Rarakyû, harmonisé avec B095, pas Lady Mary.',
'D0EBFD2':'エモノ : proie, pas nom de lieu Emon.',
'D0EC0F5':'JP libération maintenant et fête du mal et du sang ; ni dix mille ans ni conquête de la Terre.',
'D0EC0BE':'JP reproche adressé à l’interlocutrice qui dormait aussi, pas fatigue du locuteur.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_pyramide.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
