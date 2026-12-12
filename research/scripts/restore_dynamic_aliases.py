import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'thg_project.py';shutil.copyfile(f,'work/before_restored_names_thg_project.py');s=f.read_text(encoding='utf-8');needle='def validate_translation(row,rom,font):';registry='''# JP uses J. plus the current hero name in these exact three source streams.
# EN v1.0b2 replaced it with J-Elf. Only the pure name-copy command is restored.
RESTORED_PLAYER_NAMES = {
    'D0FF708': '1a4641301138303f11fd00111b4bf0d8ff',
    'D0FF8B5': '253a111b4b163731114b111a1133303d302d4411faf900443a40113f3a112c112f4030370c111f3a3a39113f3af0e1ff',
    'D0FF906': '1940330b111b4b1637310b1128333a463e11fd000b112a3a4046413000323a3ff0e3ff',
}


''';assert 'RESTORED_PLAYER_NAMES' not in s;s=s.replace(needle,registry+needle);s=s.replace("    source_tokens=special_tokens(row['english'])\n    actual_tokens=special_tokens(row['french'])", """    source_tokens=special_tokens(row['english'])
    if row['id'] in RESTORED_PLAYER_NAMES:
        signature=RESTORED_PLAYER_NAMES[row['id']]
        at=int(row['id'][1:],16);raw_source=bytes.fromhex(signature)
        if row.get('offset')!=at or row.get('raw_hex')!=signature or rom[at:at+len(raw_source)]!=raw_source:
            raise ValueError('Signature source du nom rétabli incompatible.')
        source_tokens=['<F8:0C00>']
    actual_tokens=special_tokens(row['french'])""");f.write_text(s,encoding='utf-8')
f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));d['characters'].update({'2D4':'J','2F6':'丘'});f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'projet_fr.json';shutil.copyfile(f,'work/projet_fr_before_restored_names.json');project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);texts={'D0FF708':'Je connais J. <F8:0C00> !','D0FF8B5':"À J. <F8:0C00> : duel aujourd'hui à midi, sur la colline de Piesura !",'D0FF906':'J. <F8:0C00> ? Mauvaise personne !'}
for x in project['entries']+project['assets']:
 x['japanese']=x.get('japanese','').replace('<J:2D4>','J').replace('<J:2F6>','丘')
 if x['id'] in texts:
  assert not x['french'];x.update(french=p.wrap_dialogue(texts[x['id']],rom,font),status='draft');p.validate_translation(x,rom,font);x['note']+=' JP J. suivi du nom dynamique du héros restauré par exception de commande limitée à cette signature anglaise. F8:0C00 seul autorisé, pas de saut ni de contrôle arbitraire.'
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');needle="rejection('Unsupported characters are rejected'";s=s.replace(needle,"""def dialog_mutation(identifier,text):
 def mutate(project):next(row for row in project['entries'] if row['id']==identifier)['french']=text
 return mutate
rejection('Restored aliases reject another actor index',dialog_mutation('D0FF708','J. <F8:0C01>'))
rejection('Restored aliases reject duplicated name commands',dialog_mutation('D0FF708','<F8:0C00><F8:0C00>'))
rejection('Uncurated dialogs still reject inserted name commands',dialog_mutation('D0FF71D','<F8:0C00>'))
"""+needle);f.write_text(s,encoding='utf-8')
