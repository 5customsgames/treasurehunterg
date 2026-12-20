"""Focused editor and write tests. No general build or ROM output."""
import json,sys,tempfile,tkinter as tk
from pathlib import Path
o=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(o))
import thg_editor as ui, thg_project as p, thg_audit49 as mod
rom=Path(sys.argv[1]).read_bytes()
font=p.french_font(rom)
rows=mod.sources(rom)
root=tk.Tk();root.withdraw()
edit=ui.Editor(root)
original=json.loads((o/'projet_fr.json').read_bytes())
assert len(edit.project['assets'])==len(original['assets'])+115
with tempfile.TemporaryDirectory() as tmp:
    edit.path=Path(tmp)/'copy.json'
    edit.rom=rom;edit.font=font
    for cat,n in zip(mod.LABELS,[26,15,39,35]):
        edit.category.set(mod.LABELS[cat]);edit.category_changed()
        ids=edit.tree.get_children()
        assert len(ids)==n,(cat,len(ids))
        edit.tree.selection_set(ids[0]);edit.select()
        assert str(edit.fr['state'])==('disabled' if n==39 else 'normal')
        if n!=39:
            edit.fr.insert('1.0','A' if n==35 else edit.rows[ids[0]]['english'])
            edit.check()
            print(edit.validation.get())
    assert edit.save()
    edit.open_project(edit.path)
    assert edit.project['entries']==original['entries']
    assert edit.project['assets'][:-115]==original['assets']
    assert sum(bool(x['french']) for x in edit.project['assets'][-115:])==3
legacy=json.loads((o/'projet_fr.json').read_bytes())
prior=json.loads((o/'audit_sources49.json').read_bytes())
for row in prior:
    row.update(record_id=None,game_id=None,pointer_offset=None)
prior_window=next(row for row in prior if row['id']=='D02FA6F')
prior_window['note']='Note reprise depuis Alpha50'
legacy['assets'].extend(prior)
mod.attach(legacy)
mod.attach(legacy)
assert prior_window['active'] and prior_window['note']=='Note reprise depuis Alpha50'
assert len(legacy['assets'])==len(original['assets'])+115
root.destroy()
def reject(x,text):
    try:p.validate_asset(dict(x,french=text),rom,font)
    except ValueError:return
    raise AssertionError(text)
for x in rows:
    if x['active']:
        sample=''.join(x['controls'])+'A' if x['build_support']=='event_inline' else x['english']
        p.validate_asset(dict(x,french=sample),rom,font)
        if x['build_support']!='event_inline':reject(x,x['english'].replace('<F8:00>','').replace('<F8:1E>',''))
        reject(x,x['english']+'X'*100)
    else:reject(x,'TEST')
# Only artificial strings, no French project content in this fixture.
mini=dict(format=original['format'],source_sha256=original['source_sha256'],entries=p.candidates(rom),
          assets=[dict(x,french='') for x in original['assets']]+rows)
for x in mini['entries']:x['french']=''
for x in rows:
    if x['category']=='event_choices':x['french']=x['english']
    if x['category']=='battle_objectives':x['french']=x['english']+'!'
    if x['build_support']=='event_inline':x['french']=''.join(x['controls'])+'A'
result,report=p.build_project(rom,mini)
assert report['translated']==76
for x in rows:
    if not x['active']:continue
    pc=x['offset'];end=pc+x['length']-1
    if x['category']=='event_choices':
        assert result[end:end+4]==rom[end:end+4] and result[pc:pc+2]==b'\xf8\x06'
        body=p.cpu_to_pc(int.from_bytes(result[pc+2:pc+5],'little'))
        raw=p.encode(x['french'])+p.jump(end)
        assert result[body:body+len(raw)]==raw
    elif x['build_support']=='event_inline':
        assert result[pc-5:pc]==rom[pc-5:pc]
        assert result[end:end+4]==rom[end:end+4]
        assert result[pc:end]==p.encode(x['french']).ljust(end-pc,b'\x11')
    else:
        for i in range(0x277d3,0x27893,5):
            if int.from_bytes(rom[i:i+2],'little')+0x18000==pc:
                body=int.from_bytes(result[i:i+2],'little')+0x18000
                raw=p.encode(x['french'])+b'\xff'
                assert result[body:body+len(raw)]==raw
print('OK 115 / 76',len(report['near_announcement_allocations']))
