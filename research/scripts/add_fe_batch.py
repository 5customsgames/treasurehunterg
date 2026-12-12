import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rows={
0xe8ac0:"Ça ne s'ouvre pas ?",
0xee440:"Qui êtes-vous ? Des amis du prince ?",
0xef775:"Vous serez bien récompensés...",
0xf221c:"Tu connais la chanson écrite par Falua ?",
0xf2540:"Tu me la donnes ?",
0xf2551:"Allez, donne-la-moi ! Je t'offre une Potion extrême ! D'accord ?",
0xf31c3:"La course de grenouilles ! Voulez-vous connaître les règles ?",
0xf3287:"La course de grenouilles ! À gagner : <F8:164A> ! Vous participez ?",
0xf338a:"Les balles bondissantes ! Voulez-vous connaître les règles ?",
0xf340a:"Balles bondissantes ! Prix : bague Céleste. Un essai ?",
0xf344f:"La chasse aux mouches ! Voulez-vous connaître les règles ?",
0xf34e8:"La chasse aux mouches ! À gagner : des bottes à picots ! Vous participez ?",
0xf3528:"Le Croâ-Croâ des ténèbres ! Voulez-vous connaître les règles ?",
0xf3659:"Je vous le redemande : vous participez, hein ?",
0xf3807:"Entrez le code.",
0xbe898:"nous sommes des monstres.",
}
f=r/'projet_fr.json';shutil.copyfile(f,'work/projet_fr_before_fe_batch.json');project=json.loads(f.read_text(encoding='utf-8'));f=r/'dialog_source_roots.json';d=json.loads(f.read_text(encoding='utf-8'));d['offsets']=sorted(set(d['offsets'])|set(rows));d['fe_evidence']['batch_16']='Manual EN/JP review of door, queen, spy reward, Falua song, frog trader, casino entry/rules/prizes and passcode prompts; native FE behavior established at0F35D1. Original FE and following event bytes retained. Natural scene behavior remains to verify.';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
rom=c.load_rom('work/roms/en.sfc')[1];jp=c.load_rom('work/roms/jp.sfc',True)[1];chars=json.loads((r/'jp_characters.json').read_text(encoding='utf-8'))['characters'];font=c.french_font(rom);canonical={x['offset']:x for x in p.candidates(rom)};added=[];errors=[]
for at,text in rows.items():
 row=canonical[at];assert rom[at+row['length']-1]==254
 row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']='Entrée FE ajoutée après examen manuel anglais/japonais ; terminateur et événements suivants conservés. Conditions de scène à vérifier.'
 if jp[at-1]==15:
  try:
   t,n=c.japanese_view(jp,at,chars);row.update(japanese=t,jp_alignment='same_offset_candidate',jp_raw_hex=jp[at:at+n].hex())
  except (ValueError,KeyError,IndexError):pass
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 added.append(row)
if errors:print('\n'.join(errors));raise SystemExit(1)
byid={x['id']:x for x in project['entries']};byid['D0BE891']['french']='Il demande si';byid['D0BE891']['note']+=' Suite FE BE898 désormais extraite ; question indirecte répartie en deux segments.'
byid['D0F2527']['french']=p.wrap_dialogue('Oh ! La grenouille prodige ! Quelle surprise !',rom,font);byid['D0F2527']['note']+=' Demande de don portée par la suite FE F2540 désormais extraite.'
for x in added:
 if x['offset'] in (0xbe898,0xf2540):x['note']+=' Suite de la réplique précédente, source JP commune.'
project['entries'].extend(added);project['entries'].sort(key=lambda x:x['offset']);(r/'projet_fr.json').write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/fe_translations_batch.json').write_text(json.dumps({f'D{k:06X}':v for k,v in rows.items()},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(added),'entrées FE ajoutées')
