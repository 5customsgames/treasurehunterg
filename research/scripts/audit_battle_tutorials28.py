from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr')
from thg_codec import Decoder,encode,french_font,japanese_view
from thg_project import encoded_widths
source=Path('work/roms/en.sfc').read_bytes();jp=Path('work/roms/jp.sfc').read_bytes();decoder=Decoder(source);font=french_font(source)
kanji=json.loads(Path('outputs/treasure_hunter_fr/jp_characters.json').read_text(encoding='utf-8'))['characters']
texts=[
(0x2faa0,"Arrête de tourner en rond !"),
(0x2fabb,"Appuie sur A pour attaquer !"),
(0x2fad3,"Tu regardes du mauvais côté ! Tourne-toi avec L ou R."),
(0x2faf9,"Attaquer dans le vide ne sert à rien ! Vise un ennemi !"),
(0x2fb18,"Ce n'est pas le moment de vous battre ! Attaque les monstres !"),
(0x2fb42,"Pourquoi m'attaques-tu ? Attaque plutôt les monstres !"),
(0x2fb67,"À toi de jouer ! Tu peux agir tant qu'il te reste assez d'ACT !"),
(0x2fb9a,"Sans PV, tu perds connaissance ! Éloigne-toi et laisse-moi faire !"),
(0x2fbc5,"Les plus rapides agissent en premier !"),
(0x2fbe2,"Tu peux aussi te déplacer en diagonale."),
(0x2fbfa,"Pour avancer en diagonale, garde L ou R enfoncé en bougeant."),
(0x2fc25,"La grille sous tes pieds fixe le coût de tes actions en ACT."),
(0x2fc4a,"Tu peux agir tant qu'il te reste assez de points d'ACT !"),
(0x2fc69,"FGUARD protège de face. BGUARD protège de dos et de côté."),
(0x2fc9a,"Hiaaa ! Attention : se laisser encercler te met en difficulté !"),
(0x2fcbe,"Si sa BGUARD est faible, attaque ton ennemi par-derrière !"),
(0x2fcea,"Ne vous dispersez pas ! Unissez vos forces pour combattre !"),
(0x2fd0e,"Ouvre le menu avec X et ferme-le avec B ! Hiaaa !"),
(0x2fd39,"Dans le menu, examine un ennemi pour connaître ses capacités."),
(0x2fd60,"Pour utiliser un objet, ouvre le menu avec X."),
(0x2fd83,"S'équiper ne coûte aucun ACT. Utiliser ou lancer un objet, si !"),
(0x2fdaf,"La couleur de la grille fixe le coût de tes actions en ACT."),
(0x2fddc,"Sans grille, un pas coûte 1 ACT. Tu peux donc aller plus loin !"),
(0x2fe0c,"Le coût en ACT augmente du bleu au jaune, puis au rouge !"),
(0x2fe3d,"Certains objets sont efficaces quand tu les lances sur l'ennemi !"),
(0x2fe63,"Tu peux aussi lancer des crocs pour blesser tes ennemis !"),
(0x2fe8e,"Lance un remède à un allié pour le soigner à distance !"),
(0x2febe,"Relâche une grenouille : peu après, elle fonce sur l'ennemi !"),
(0x2feea,"Vise d'abord ceux qui attaquent en série ou appellent du renfort !"),
(0x2ff15,"Un ennemi te gêne ? Un coup de hache l'enverra valser !")]
rows=[]
for start,text in texts:
 header=bytes.fromhex('0d90040e00') if start==0x2fd83 else bytes.fromhex('8a010d30440e00')
 assert source[start-len(header):start]==jp[start-len(header):start]==header
 decoded=decoder.decode(start);jtext,jlen=japanese_view(jp,start,kanji);words=text.split();lines=[];line=''
 for word in words:
  candidate=(line+' '+word).strip()
  if line and encoded_widths(encode(candidate),source,font)[0]>216:lines.append(line);line=word
  else:line=candidate
 if line:lines.append(line)
 assert len(lines)<=2,(hex(start),lines)
 french='\n'.join(lines);widths=encoded_widths(encode(french),source,font);assert max(widths)<=216
 rows.append(dict(id=f'D{start:06X}',offset=start,length=decoded['length'],raw_hex=source[start:start+decoded['length']].hex(),header_hex=header.hex(),english=decoded['text'],japanese=jtext,jp_raw_hex=jp[start:start+jlen].hex(),jp_alignment='same_offset_and_identical_script_header',french=french,status='draft',category='tutorials',max_lines=2,widths=widths,note='Japanese meaning takes priority over English; remaining <J:...> kanji are unresolved. Native 0E00 combat window: two visible lines.'))
prior=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));spans=[(e['offset'],e['offset']+e['length']) for e in prior['entries']]
assert not any(a<e['offset']+e['length'] and e['offset']<b for e in rows for a,b in spans)
report={'source_sha256':hashlib.sha256(source).hexdigest(),'count':len(rows),'rows':rows,'status':'Research catalog, not integrated in editor/compiler yet','findings':['30 additional battle tutorials bypass Event-0F extraction via event0E00','English meaning diverges from Japanese in several slots, including speed order, grid costs, flank defense and priority enemies','Only two visible lines; initial three-line native probe clipped','Additional combat announcement/bitmap text remains to be mapped']}
Path('work/battle_tutorials_audit28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(rows),'guarded Japanese-aligned two-line French drafts, no catalog overlap')
