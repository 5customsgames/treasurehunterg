from pathlib import Path
import json,shutil,hashlib
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.20','ALPHA 0.21',1).replace('3 494 champs','3 496 champs').replace('treasure_hunter_fr_alpha20.ips','treasure_hunter_fr_alpha21.ips').replace('neuf champs graphiques : sept pour les\n  sauvegardes/confirmation, deux pour le titre','onze champs graphiques : sept pour les\n  sauvegardes/confirmation, quatre pour le titre et ses crédits').replace('avec ses pixels d’origine','avec la même police que NOUVEAU JEU').replace('thg_graphics.py / thg_title.py / thg_places.py / thg_lz.py','thg_graphics.py / thg_title.py / thg_credits.py / thg_places.py / thg_lz.py')
s+='''
ALPHA 0.21 — TYPOGRAPHIE ET CRÉDITS
Les choix NOUVEAU JEU et CONTINUE utilisent désormais la même police.
Les deux anciennes lignes anglaises au-dessus sont remplacées par :
  Traduction Française
  5CUSTOMS
Les deux lignes sont centrées et utilisent le style de la petite police de
THG English Release. Les glyphes existants ont été repris à l’identique ;
les lettres françaises complémentaires incluent la cédille. Aucun logo-image
n’est affiché. Ces textes sont éditables dans Menus, T002 et T003, sur96 pixels
par ligne. Ils sont indépendants des choix T000/T001, qui gardent leur police
plus grande. Le curseur et les autres logos restent intacts.
Le nouveau dossier de l’atelier est Documents/ChatGPT/Translation.
Les recherches et essais locaux restent accessibles par le dossier work ;
ils ne sont pas nécessaires pour utiliser le paquet de retouche.
''';p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';s=p.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.20','NOTES TECHNIQUES ALPHA 0.21',1);s+='''
ALPHA21 — PETITE POLICE DES CRÉDITS
T000/T001 sont tous deux redessinés par le même moteur de texte lorsque l’un
des choix est retouché. T002/T003 remplacent les deux rangées originales de
crédits,96x8 pixels chacune, sur les six sprites existants. Aucun changement
à leur descripteur, aux palettes ou aux fonctions d’affichage n’est nécessaire.
Les rangées touchées sont les tuiles0..0B et10..1B de la partie sprite du
fluxDFBC55 (offsets décompressés1000..1180 et1200..1380).
Le moteur thg_credits reprend les glyphes exacts de la ligne anglaise native.
Le test reconstruit THG·English Release 2002 à l’octet près, largeur80 pixels.
Traduction Française=74 pixels et5CUSTOMS=33. Cédille sur les rangées5/6,
comme les descendantes du g d’origine. Texte blanc couleurOBJ1, centré avec
une erreur d’arrondi maximale d’un demi-pixel.
Les prototypes de logo-image ne sont ni activés ni distribués. Les deux appels
28652/28660 et le descripteur de crédits286E5 restent identiques à la source.
Seules les images expérimentales de travail ont utilisé un crochet de palette.
''';p.write_text(s,encoding='utf-8')
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.21',total_french_drafts=3496,built_rom_sha256=sha(Path('work/treasure_hunter_fr_alpha21_candidate.sfc')));d['menus'].update(extracted_entries=44,records=44,french_drafts=43);d['title'].update(fields=4,continue_original_bitmap_preserved=False,same_font_both_choices=True,credit_lines=['Traduction Française','5CUSTOMS'],credit_widths=[74,33],credit_font='Original THG English Release tiny font with matching extensions',logo_enabled=False);d['user_title_preferences'].update(same_font_both_choices=True,credit_lines=['Traduction Française','5CUSTOMS'],logo_enabled=False);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'CREDITS.txt';s=p.read_text(encoding='utf-8');s+='\nCrédit français affiché sur l’écran titre : 5CUSTOMS.\n';p.write_text(s,encoding='utf-8')
shutil.copyfile('work/emulation/alpha21_credit_text_final/frame02400.png',r/'apercu_titre_fr.png')
print('Updated alpha21 credit text documentation and preview')
