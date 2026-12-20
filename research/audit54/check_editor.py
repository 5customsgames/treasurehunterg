"""Test real Editor open/filter/select/save/export methods.
Use Tk when a display is available; otherwise emulate only the widget interfaces.
The compiler, data validation, project IO and export are never mocked.
"""
import argparse
import hashlib
import json
import shutil
import sys
import tkinter as tk
from pathlib import Path
from unittest.mock import patch

TOOL=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(TOOL))
import thg_editor as ui
import thg_audit49 as audit
import thg_project as compiler

class Variable:
    def __init__(self,value=''):self.value=value
    def get(self):return self.value
    def set(self,value):self.value=value

class Widget:
    def __init__(self):self.settings={};self.text='';self.modified=False
    def configure(self,**kwargs):self.settings.update(kwargs)
    def __getitem__(self,key):return self.settings.get(key)
    def delete(self,*args):self.text=''
    def insert(self,index,text):self.text=text
    def get(self,*args):return self.text
    def edit_modified(self,value=None):
        if value is None:return self.modified
        self.modified=value
    def title(self,*args):pass

class Tree:
    def __init__(self):self.rows={};self.selected=()
    def get_children(self):return tuple(self.rows)
    def delete(self,*ids):
        for i in ids:self.rows.pop(i,None)
        self.selected=()
    def insert(self,parent,pos,iid,values):self.rows[iid]=values
    def exists(self,iid):return iid in self.rows
    def selection(self):return self.selected
    def selection_set(self,iid):
        if iid not in self.rows:raise ValueError('Sélection absente '+iid)
        self.selected=(iid,)
    def see(self,*args):pass

def make_editor():
    try:root=tk.Tk()
    except tk.TclError:
        edit=ui.Editor.__new__(ui.Editor)
        edit.project=None;edit.path=None;edit.current=None;edit.rows={}
        edit.loading=False;edit.dirty=False;edit.rom=None;edit.font=None;edit.base=None
        edit.loaded_hash=None;edit.jp_base=None
        for name in ('query','filter','category','field_filter','role_filter','rom_path','status',
                     'canonical_name','summary','validation','rom_path_jp','base_info'):
            setattr(edit,name,Variable())
        for name in ('root','fields_widget','roles_widget','en','jp','fr','note','meta',
                     'canonical_widget','reflow_button','export_button','export_us_rom_button',
                     'export_jp_button','export_jp_rom_button'):
            setattr(edit,name,Widget())
        edit.tree=Tree()
        return edit,None,'controller_widget_stubs'
    root.withdraw()
    return ui.Editor(root),root,'native_tk'

def run(args):
    build_dir=args.build_dir
    project=build_dir/'projet_fr_alpha54.json'
    target=build_dir/'full.sfc'
    expected=target.read_bytes()
    output=build_dir/'editor_export.sfc'
    copy_path=build_dir/'editor_roundtrip.json'
    if output.exists() or copy_path.exists():
        raise ValueError('Sorties éditeur existantes.')
    shutil.copyfile(project,copy_path)
    editor,root,mode=make_editor()
    errors=[];infos=[]
    try:
        with patch.object(ui.messagebox,'showerror',side_effect=lambda *v:errors.append(v)), \
             patch.object(ui.messagebox,'showinfo',side_effect=lambda *v:infos.append(v)), \
             patch.object(ui.filedialog,'asksaveasfilename',return_value=str(output)):
            editor.open_project(copy_path)
            editor.set_rom(args.english)
            assert editor.rom is not None
            assert str(editor.export_us_rom_button['state'])=='normal'
            counts={}
            for category,n in [('battle_objectives',26),('event_choices',15),('event_windows',74),('audit_events',0)]:
                editor.category.set(audit.LABELS[category])
                editor.category_changed()
                ids=editor.tree.get_children()
                assert len(ids)==n,(category,len(ids))
                counts[category]=len(ids)
                for i in ids:
                    editor.tree.selection_set(i);editor.select()
                    row=editor.rows[i]
                    assert row['french'] and row['status']=='draft'
                    assert str(editor.fr['state'])=='normal'
                    editor.check()
                    raw,widths=compiler.validate_asset(row,editor.rom,editor.font)
                    assert 'vérifier en jeu' in editor.validation.get()
            # Verify that a real edit can be saved/reloaded, and then restore it
            # before compilation. Never mutate the release project.
            editor.category.set(audit.LABELS['event_windows'])
            editor.category_changed()
            editor.tree.selection_set('D0A13C7');editor.select()
            old=editor.fr.get('1.0','end-1c')
            editor.fr.delete('1.0','end');editor.fr.insert('1.0','Oui')
            assert editor.save()
            editor.open_project(copy_path)
            assert editor.rows['D0A13C7']['french']=='Oui'
            editor.category.set(audit.LABELS['event_windows']);editor.category_changed()
            editor.tree.selection_set('D0A13C7');editor.select()
            editor.fr.delete('1.0','end');editor.fr.insert('1.0',old)
            assert editor.save()
            editor.open_project(copy_path)
            assert editor.rows['D0A13C7']['french']==old
            original=json.loads(project.read_bytes())
            assert editor.project==original, 'Projet modifié après aller-retour'
            editor.export_as('us_rom')
            assert not errors,errors
            assert output.read_bytes()==expected,'Export ROM différent de la compilation Alpha54'
            result={'mode':mode,'counts':counts,'validated_fields':115,
                    'edit_save_reopen':True,'export_us_rom':True,
                    'rom_sha256':hashlib.sha256(expected).hexdigest(),
                    'rom_bytes':len(expected),'identical_to_full_build':True,
                    'mesen':'not_run'}
            (build_dir/'editor_verification.json').write_text(json.dumps(result,indent=2)+'\n')
            print(result,flush=True)
    finally:
        if root:root.destroy()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english');parser.add_argument('build_dir',type=Path)
    run(parser.parse_args())
