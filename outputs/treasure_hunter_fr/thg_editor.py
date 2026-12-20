"""Local French text editor. Standard Python + tkinter; no server or network."""
import json
import hashlib
import re
import thg_battle_tutorials
import thg_inventory_commands
import thg_hud_status
import thg_places_banners
from pathlib import Path
import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from thg_codec import load_rom,french_font
import thg_bases
import thg_audit49
import thg_audit55
import thg_audit56
from thg_project import build_project,make_ips,validate_translation,validate_asset,wrap_dialogue,CATEGORIES,validate_screen_line,CREDITS_LINE_MAX,INTRO_LINE_MAX

HERE=Path(__file__).resolve().parent


def rom_payload_with_header(source_path, target_rom, japanese=False):
    """Return the target ROM with the source file's copier header, if present.

    load_rom handles raw .sfc/.smc files and ZIP archives, validates the exact
    expected source image, and returns the optional 512-byte header.
    """
    header, _ = load_rom(source_path, japanese)
    return header + bytes(target_rom)


class Editor:
    def __init__(self,root):
        self.root=root;self.project=None;self.path=None;self.current=None;self.rows={}
        self.loading=False;self.dirty=False;self.rom=None;self.font=None;self.base=None
        self.loaded_hash=None;self.jp_base=None
        root.title('Treasure Hunter G — Atelier français (prototype)')
        root.geometry('1250x820');root.minsize(1000,680)
        style=ttk.Style();style.theme_use('clam');style.configure('.',font=('Segoe UI',10))
        style.configure('Treeview',rowheight=27)
        self.query=tk.StringVar();self.filter=tk.StringVar(value='Tous')
        self.category=tk.StringVar(value='Toutes les catégories')
        self.field_filter=tk.StringVar(value='Tous les champs')
        self.role_filter=tk.StringVar(value='Tous les rôles')
        self.rom_path=tk.StringVar();self.status=tk.StringVar(value='todo')
        self.canonical_name=tk.StringVar()
        self.summary=tk.StringVar();self.validation=tk.StringVar()
        toolbar=ttk.Frame(root,padding=10);toolbar.pack(fill='x')
        buttons=[]
        for label,command in [('Ouvrir un projet',self.open_dialog),('Enregistrer',self.save),('Enregistrer sous',self.save_as),
                              ('Choisir la ROM US',self.choose_rom),('Choisir la ROM JP',self.choose_japanese_rom)]:
            button=ttk.Button(toolbar,text=label,command=command);buttons.append(button);button.pack(side='left',padx=(0,8))
        self.rom_path_jp=tk.StringVar()
        ttk.Label(root,textvariable=self.rom_path,padding=(12,0,12,2),foreground='#555555').pack(fill='x')
        ttk.Label(root,textvariable=self.rom_path_jp,padding=(12,0,12,4),foreground='#555555').pack(fill='x')
        exports=ttk.Frame(root,padding=(10,0,10,6));exports.pack(fill='x')
        self.export_button=ttk.Button(exports,text='IPS US → FR',command=self.export,state='disabled')
        self.export_button.pack(side='left',padx=(0,8))
        self.export_us_rom_button=ttk.Button(exports,text='ROM française US',command=lambda:self.export_as('us_rom'),state='disabled')
        self.export_us_rom_button.pack(side='left',padx=(0,8))
        self.export_jp_button=ttk.Button(exports,text='IPS JP → FR',command=lambda:self.export_as('jp_ips'),state='disabled')
        self.export_jp_button.pack(side='left',padx=(0,8))
        self.export_jp_rom_button=ttk.Button(exports,text='ROM française JP',command=lambda:self.export_as('jp_rom'),state='disabled')
        self.export_jp_rom_button.pack(side='left',padx=(0,8))
        self.base_info=tk.StringVar(value='Aucune ROM chargée : la compilation exige la base US exacte (SHA256 + CRC32 + checksum en-tête vérifiés avant tout patch).')
        ttk.Label(root,textvariable=self.base_info,justify='left',padding=(12,0,12,4),foreground='#555555',wraplength=1210).pack(fill='x')
        ttk.Label(root,text='La compilation française utilise la base US. La ROM japonaise originale peut ensuite servir de source au patch IPS JP → FR. Validation en jeu encore partielle.',
                  padding=(12,2,12,8),foreground='#73540b').pack(fill='x')
        body=ttk.Panedwindow(root,orient='horizontal');body.pack(fill='both',expand=True,padx=10)
        left=ttk.Frame(body);right=ttk.Frame(body);body.add(left,weight=2);body.add(right,weight=3)
        categories=ttk.Combobox(left,textvariable=self.category,
                               values=('Toutes les catégories',*CATEGORIES.values()),state='readonly')
        categories.pack(fill='x',pady=(0,7));categories.bind('<<ComboboxSelected>>',self.category_changed)
        detail_filters=ttk.Frame(left);detail_filters.pack(fill='x',pady=(0,7))
        fields=ttk.Combobox(detail_filters,textvariable=self.field_filter,
                            values=('Tous les champs','Noms','Descriptions','Effets en combat','Répliques','Messages'),state='readonly',width=19)
        fields.pack(side='left',fill='x',expand=True);fields.bind('<<ComboboxSelected>>',lambda _:self.refresh())
        self.fields_widget=fields
        roles=ttk.Combobox(detail_filters,textvariable=self.role_filter,
                           values=('Tous les rôles','Ennemis','Personnages','Objets invoqués','Emplacements réservés'),state='readonly',width=21)
        roles.pack(side='left',fill='x',expand=True,padx=(8,0));roles.bind('<<ComboboxSelected>>',lambda _:self.refresh())
        self.roles_widget=roles
        search=ttk.Frame(left);search.pack(fill='x',pady=(0,7))
        ttk.Entry(search,textvariable=self.query).pack(side='left',fill='x',expand=True)
        combo=ttk.Combobox(search,textvariable=self.filter,values=('Tous','Traduits','À traduire','Lus en émulateur'),state='readonly',width=17)
        combo.pack(side='left',padx=(8,0));combo.bind('<<ComboboxSelected>>',lambda _:self.refresh())
        self.tree=ttk.Treeview(left,columns=('id','state','text'),show='headings',selectmode='browse')
        for key,label,width in [('id','ID / champ',135),('state','État',65),('text','Texte anglais',245)]:
            self.tree.heading(key,text=label);self.tree.column(key,width=width,stretch=key=='text')
        scroll=ttk.Scrollbar(left,orient='vertical',command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set);scroll.pack(side='right',fill='y');self.tree.pack(fill='both',expand=True)
        self.tree.bind('<<TreeviewSelect>>',self.select)
        self.meta=ttk.Label(right,text='Sélectionnez une réplique.',padding=(8,0,0,6));self.meta.pack(fill='x')
        tabs=ttk.Notebook(right);tabs.pack(fill='both',expand=True,padx=(8,0))
        self.en=self.source_tab(tabs,'Anglais');self.jp=self.source_tab(tabs,'Japonais (table partielle)')
        fr_box=ttk.LabelFrame(right,text='Français — retours à la ligne explicites',padding=8)
        fr_box.pack(fill='both',expand=True,padx=(8,0),pady=(10,5))
        self.reflow_button=ttk.Button(fr_box,text='Répartir les lignes',command=self.reflow)
        self.reflow_button.pack(anchor='e',pady=(0,5))
        self.fr=tk.Text(fr_box,height=7,wrap='word',font=('Segoe UI',12),undo=True)
        self.fr.pack(fill='both',expand=True);self.fr.bind('<<Modified>>',self.modified)
        options=ttk.Frame(right,padding=(8,2));options.pack(fill='x')
        ttk.Label(options,text='État éditorial :').pack(side='left')
        state=ttk.Combobox(options,textvariable=self.status,values=('todo','draft','reviewed'),state='readonly',width=12)
        state.pack(side='left',padx=8);state.bind('<<ComboboxSelected>>',lambda _:self.mark_dirty())
        ttk.Label(options,text='todo = à faire · draft = brouillon · reviewed = relu').pack(side='left')
        glossary=ttk.Frame(right,padding=(8,3));glossary.pack(fill='x')
        ttk.Label(glossary,text='Nom complet (glossaire, hors ROM) :').pack(side='left')
        self.canonical_widget=ttk.Entry(glossary,textvariable=self.canonical_name)
        self.canonical_widget.pack(side='left',fill='x',expand=True,padx=(8,0))
        self.canonical_name.trace_add('write',lambda *_:self.mark_dirty())
        ttk.Label(right,textvariable=self.validation,wraplength=650,padding=(8,6),foreground='#28536b').pack(fill='x')
        notes=ttk.LabelFrame(right,text='Notes de traduction / contexte',padding=6)
        notes.pack(fill='x',padx=(8,0),pady=(2,8))
        self.note=tk.Text(notes,height=3,wrap='word',font=('Segoe UI',10));self.note.pack(fill='x')
        self.note.bind('<<Modified>>',self.modified)
        ttk.Label(root,textvariable=self.summary,padding=10).pack(fill='x')
        self.query.trace_add('write',lambda *_:self.refresh())
        root.bind('<Control-s>',lambda _:self.save());root.protocol('WM_DELETE_WINDOW',self.close)
        inventory=HERE/'inventaire_roms.json'
        if inventory.exists():
            items=json.loads(inventory.read_text(encoding='utf-8'))
            en=next((e['archive'] for e in items if e['language']=='en'),None)
            if en and Path(en).exists():self.set_rom(en,quiet=True)
        default=HERE/'projet_fr.json'
        if default.exists():self.open_project(default)
        self.update_export_states()

    def source_tab(self,tabs,title):
        frame=ttk.Frame(tabs,padding=6);tabs.add(frame,text=title)
        text=tk.Text(frame,height=9,wrap='word',font=('Segoe UI',11),state='disabled')
        text.pack(fill='both',expand=True);return text

    @staticmethod
    def set_text(widget,value,readonly=False):
        widget.configure(state='normal');widget.delete('1.0','end');widget.insert('1.0',value)
        widget.edit_modified(False)
        if readonly:widget.configure(state='disabled')

    def mark_dirty(self):
        if self.loading:return
        self.dirty=True
        self.root.title('Treasure Hunter G — Atelier français *')

    def modified(self,event):
        widget=event.widget
        if not widget.edit_modified():return
        widget.edit_modified(False)
        if self.loading:return
        self.mark_dirty();self.check()

    def stash(self):
        if self.current and self.project:
            row=self.rows[self.current]
            row.update(french=self.fr.get('1.0','end-1c'),status=self.status.get(),note=self.note.get('1.0','end-1c'))
            if row.get('family') in ('credits','intro'):
                self.project[row['family']]['lines'][row['id'].split('.',1)[1]]=row['french']
                return
            if row.get('kind')=='name':row['canonical_french']=self.canonical_name.get()

    def reflow(self):
        if not self.current:return
        if self.rom is None:
            self.validation.set('Choisissez la ROM anglaise pour calculer la largeur des lignes.');return
        row=dict(self.rows[self.current])
        if row.get('family') not in ('events','battle_tutorials') or not row.get('active',True):return
        before=self.fr.get('1.0','end-1c')
        try:
            row['french']=wrap_dialogue(before,self.rom,self.font,line_width=216 if row['id'] in thg_battle_tutorials.IDS else None)
            if row['french']:validate_translation(row,self.rom,self.font)
        except ValueError as exc:
            self.validation.set(str(exc)+' Texte conservé.');return
        if row['french']==before:return
        self.fr.edit_separator();automatic=self.fr.cget('autoseparators')
        self.fr.configure(autoseparators=False)
        try:
            self.fr.delete('1.0','end');self.fr.insert('1.0',row['french'])
        finally:self.fr.configure(autoseparators=automatic)
        self.fr.edit_separator();self.fr.edit_modified(False);self.mark_dirty();self.check()

    def category_changed(self,_=None):
        self.field_filter.set('Tous les champs');self.role_filter.set('Tous les rôles')
        category=next((key for key,label in CATEGORIES.items() if label==self.category.get()),None)
        values=('Tous les champs','Répliques') if category in ('dialogues','tutorials') else ('Tous les champs','Noms') if category=='bestiary' else ('Tous les champs','Noms','Descriptions') if category=='skills' else ('Tous les champs','Noms','Descriptions','Effets en combat') if category in ('items','equipment','key_items') else ('Tous les champs','Noms') if category in ('places','place_banners') else ('Tous les champs','Noms','Descriptions','Effets en combat','Répliques')
        if category in thg_audit49.LABELS or category in thg_audit55.LABELS or category in thg_audit56.LABELS or category in ('menus','combat_messages','hud','credits','intro'):values=('Tous les champs','Messages')
        elif category is None:values=(*values,'Messages')
        self.fields_widget.configure(values=values)
        self.roles_widget.configure(state='readonly' if category in (None,'bestiary') else 'disabled')
        self.refresh()

    def check(self):
        if not self.current:return
        row=dict(self.rows[self.current]);row['french']=self.fr.get('1.0','end-1c')
        if row.get('family') in ('credits','intro'):
            self.screen_line_status(row);return
        if row.get('family')=='place_banners':
            if not row['french']:self.validation.set('Vide : le texte anglais d’origine sera conservé.');return
            if self.rom is None:self.validation.set('Choisissez la ROM anglaise pour vérifier les glyphes et la largeur.');return
            try:raw,widths=validate_asset(row,self.rom,self.font)
            except ValueError as exc:self.validation.set(str(exc));return
            actif=bool(self.project.get('place_banners_active')) if self.project else False
            etat='drapeau place_banners_active actif : écriture au build' if actif else 'drapeau place_banners_active inactif : aucune écriture au build, ROM de référence inchangée'
            self.validation.set(f"Pool de bannières 2472A7 : {len(row['french'])}/{thg_places_banners.MAX_TEXT} caractères ({widths[0]} px) · police événement sans accents ni chiffres · {etat}.");return
        if row.get('family')=='audit56':
            hint=(f"{row['length']-1} octets disponibles en place · 216 px" if row['build_support']=='event_inline' else "Relocalisation F8:06 · 216 px par ligne max")
            if not row['french'] or self.rom is None:
                self.validation.set(hint+' · '+('Source anglaise conservée.' if not row['french'] else 'Choisir la ROM US pour vérifier.'));return
            try:
                raw,widths=validate_asset(row,self.rom,self.font)
                self.validation.set(hint+' · '+str(widths)+' px · vérifier en jeu.')
            except ValueError as exc:self.validation.set(str(exc))
            return
        if row.get('family')=='audit55':
            if row['category']=='battle_objectives_extra':
                hint=f"Conserver <F8:1E> · {row['length']-1} octets en place · deux lignes de 224 px max"
            elif row['build_support']=='event_inline':
                hint=f"{row['length']-1} octets disponibles en place · {row['english'].count(chr(10))+1} ligne(s) max · 216 px"
            else:
                hint="Relocalisation F8:06 / trampoline · 216 px par ligne max"
            if not row['french'] or self.rom is None:
                self.validation.set(hint+' · '+('Source anglaise conservée.' if not row['french'] else 'Choisir la ROM US pour vérifier.'));return
            try:
                raw,widths=validate_asset(row,self.rom,self.font)
                self.validation.set(hint+' · '+str(widths)+' px · vérifier en jeu.')
            except ValueError as exc:self.validation.set(str(exc))
            return
        if row.get('family')=='audit49':
            if not row['active']:
                self.validation.set('Consultation et notes uniquement. Réinsertion à vérifier.');return
            choice=row['category']=='event_choices'
            hint=(str(row['english'].count('<F8:00>')+1)+' réponses séparées par <F8:00> · 96 px par réponse (provisoire)' if choice else 'Conserver <F8:1E> · deux lignes de 224 px maximum')
            if row['build_support']=='event_inline':
                hint=f"{row['length']-1} octets disponibles · {row['english'].count(chr(10))+1} ligne(s) maximum · 216 px par ligne"
            if row['id'] in thg_audit49.LAYOUT54:
                hint='Disposition fixe : conserver les espaces et les références d’origine'
            if row['id'] in thg_audit49.NUMERIC54:
                hint='Code numérique : conserver 1 / 2 / 3 ; aucune réécriture ROM'
            if not row['french'] or self.rom is None:
                self.validation.set(hint+' · '+('Source anglaise conservée.' if not row['french'] else 'Choisir la ROM US pour vérifier.'));return
            try:
                raw,widths=validate_asset(row,self.rom,self.font)
                self.validation.set(hint+' · '+str(widths)+' px · vérifier en jeu.')
            except ValueError as exc:self.validation.set(str(exc))
            return
        if not row.get('active',True):
            self.validation.set('Champ de remplissage ou inutilisé : conserver la valeur source.');return
        if not row['french']:self.validation.set('Vide : le texte anglais sera conservé.');return
        if self.rom is None:self.validation.set('Choisissez la ROM anglaise pour vérifier les glyphes et la largeur.');return
        try:
            validator=validate_asset if row.get('family') in ('inventory','battle_units','abilities','menu_messages','menu_graphics','place_labels','title_graphics','interface_graphics','hud_status','inventory_commands','battle_announcements','battle_banner') else validate_translation
            raw,widths=validator(row,self.rom,self.font)
            if row.get("family")=="hud_status":
                self.validation.set(f"Panneau de statut : {widths[0]} px / maximum {thg_hud_status.maximum(row['id'])} · capitales sans accents (8 px), deux-points final possible, valeurs conservées.");return
            if row.get("family")=="inventory_commands":
                self.validation.set(f"Action d’inventaire : {widths[0]} px / {thg_inventory_commands.maximum(row['id'])} · police contextuelle, capitales françaises.");return
            if row.get("family")=="interface_graphics":
                detail=" Les 24 premiers pixels sont aussi affichés dans les lignes de personnalisation : TOUCHES y donne TOUCHE." if row['id']=='U009.message' else ""
                self.validation.set(f"Menu : {widths[0]} px · capitales françaises. La construction vérifie la place après compression."+detail);return
            if row.get("family")=="place_labels":
                self.validation.set(f"Deux lignes de 64 px maximum · lignes : {widths} px · petite police française.");return
            if row.get("family")=="title_graphics":
                if row["id"] in ("T002.message","T003.message"):
                    self.validation.set(f"Crédits : {widths[0]} px / 96 · petite police d’origine, texte centré.");return
                self.validation.set(f"Titre : {widths[0]} px / 96 · police graphique française.");return
            if row.get("family")=="menu_graphics":
                self.validation.set(f"Lignes : {', '.join(str(w) for w in widths)} px · police graphique sans accents. La construction vérifie aussi la place après compression.");return
            if row['id'] in thg_battle_tutorials.IDS:
                self.validation.set(f"Conseil de combat : deux lignes maximum, 216 px par ligne · lignes : {widths} px.");return
            if row.get('family')=='battle_announcements':
                self.validation.set(f"Annonce de combat : une ligne, {widths[0]} px / 224 · texte centré ; conserver les commandes et le nombre.");return
            if row.get('family')=='battle_banner':
                self.validation.set(f"Bandeau de combat : {widths[0]} px / 96 · capitales françaises, police grasse inclinée. Compression vérifiée à l’export.");return
            measure="choix" if row.get("build_support")=="choice_stream" else "lignes"
            self.validation.set(f"{len(raw)} octets · {measure} : {', '.join('?' if w is None else str(w) for w in widths)} px. Affichage en émulateur à vérifier.")
        except ValueError as exc:self.validation.set(str(exc))

    def screen_line_status(self,row):
        key=row['id'].split('.',1)[1]
        if not row['french']:
            self.validation.set(f"Rang {key} : ligne vide, elle restera vierge à l'écran.");return
        try:
            count=validate_screen_line(row)
        except ValueError as exc:
            self.validation.set(str(exc));return
        maximum=CREDITS_LINE_MAX if row.get('family')=='credits' else INTRO_LINE_MAX
        detail=' ; guillemets des rangs 0 et 3 ajoutés automatiquement au build.' if row.get('family')=='credits' else '.'
        self.validation.set(f"Rang {key} : {count} caractères / {maximum} · ligne centrée, police de tuiles d'origine{detail}")

    def screen_rows(self,category):
        """Lignes synthétiques des sections projet « credits » et « intro » : une ligne par cellule.
        Le texte anglais d'origine (dictionnaire projet « en », même clé que « lines ») sert de référence."""
        section=self.project.get(category) or {}
        english=section.get('en') or {}
        rows=[]
        for key,text in section.get('lines',{}).items():
            rows.append(dict(id=f"{category}.{key}",kind='message',family=category,category=category,
                             english=english.get(key,''),japanese='',french=text,status='draft',note='',subject='',
                             active=True,confidence='none',jp_alignment='none',offset=0))
        return rows

    def refresh(self):
        if self.project is None:return
        self.stash();selected=self.current;needle=self.query.get().casefold();kind=self.filter.get()
        category=next((key for key,label in CATEGORIES.items() if label==self.category.get()),None)
        if category in ('credits','intro'):
            all_rows=self.screen_rows(category)
            for row in all_rows:self.rows[row['id']]=row
        else:
            all_rows=self.project['entries']+self.project.get('assets',[])
        field={'Noms':'name','Descriptions':'description','Effets en combat':'battle_use','Répliques':'dialog','Messages':'message'}.get(self.field_filter.get())
        role={'Ennemis':'enemy','Personnages':'character','Objets invoqués':'summoned_object','Emplacements réservés':'placeholder'}.get(self.role_filter.get())
        self.tree.delete(*self.tree.get_children())
        for row in all_rows:
            if category and row.get('category','dialogues')!=category:continue
            if field and row.get('kind')!=field:continue
            if role and row.get('battle_role')!=role:continue
            if kind=='Traduits' and not row['french']:continue
            if kind=='À traduire' and row['french']:continue
            if kind=='Lus en émulateur' and row['confidence']!='observed':continue
            if needle and needle not in ' '.join((row['id'],row.get('subject',''),row.get('canonical_french',''),row['english'],row['japanese'],row['french'],row['note'])).casefold():continue
            preview=row['english'].replace('\n',' / ')
            if row.get('family') in ('inventory','abilities') and row.get('kind')!='name':
                prefix='I' if row['family']=='inventory' else 'S'
                parent=self.rows.get(f"{prefix}{row['record_id']:03d}.name",{})
                subject=parent.get('canonical_french') or parent.get('french') or row.get('subject','')
                subject=re.sub(r'<ICON:[0-9A-Fa-f]+>','',subject).strip()
                preview=subject+' — '+preview
            self.tree.insert('', 'end',iid=row['id'],values=(row['id'],row['status'],preview[:100]))
        group=[e for e in all_rows if category is None or e.get('category','dialogues')==category]
        translated=sum(bool(e['french']) for e in group)
        objects=len({(e['family'],e['record_id']) for e in group if e.get('family') in ('inventory','battle_units','abilities')})
        coverage='Extraction en attente.' if category and self.project.get('categories',{}).get(category,{}).get('extraction')=='pending' else 'Couverture partielle.'
        self.summary.set(f"{self.category.get()} · {len(group)} champs extraits"+(f" / {objects} fiches" if objects else '')+f" · {translated} champs français · {len(self.tree.get_children())} affichés. {coverage}")
        if selected and self.tree.exists(selected):self.tree.selection_set(selected);self.tree.see(selected)
        else:
            self.current=None;children=self.tree.get_children()
            if children:self.tree.selection_set(children[0]);self.select()
            else:
                self.loading=True
                for widget in (self.en,self.jp):self.set_text(widget,'',True)
                for widget in (self.fr,self.note):self.set_text(widget,'')
                self.fr.configure(state='disabled');self.canonical_name.set('');self.canonical_widget.configure(state='disabled')
                self.reflow_button.configure(state='disabled')
                self.loading=False;self.meta.configure(text='Aucune entrée dans cette vue. '+coverage);self.validation.set('')

    def select(self,_=None):
        selected=self.tree.selection()
        if not selected or selected[0]==self.current:return
        self.stash();self.current=selected[0];row=self.rows[self.current];self.loading=True
        en_ref=row['english']
        if row.get('family') in ('credits','intro') and not en_ref:en_ref='(rang vide)'
        self.set_text(self.en,en_ref,True);self.set_text(self.jp,row['japanese'] or 'Pas encore aligné avec le japonais.',True)
        self.set_text(self.fr,row['french']);self.set_text(self.note,row['note']);self.status.set(row['status'])
        self.fr.configure(state='normal' if row.get('active',True) else 'disabled')
        self.reflow_button.configure(state='normal' if row.get('family') in ('events','battle_tutorials') and row.get('active',True) else 'disabled')
        self.canonical_name.set(row.get('canonical_french',''))
        self.canonical_widget.configure(state='normal' if row.get('kind')=='name' else 'disabled')
        field={'name':'Nom','description':'Description','battle_use':'Effet en combat','dialog':'Réplique','message':'Message du moteur'}.get(row.get('kind'),'Réplique')
        role={'enemy':'Ennemi','character':'Personnage','summoned_object':'Objet invoqué','placeholder':'Réservé'}.get(row.get('battle_role'),'')
        if row.get('family')=='abilities':
            role={'weapon_technique':'Technique d’arme','trap':'Piège','magic':'Sort'}.get(row.get('ability_type'),'')
            if row.get('duplicate_of_slot') is not None:role+=f" · copie du slot {row['duplicate_of_slot']}"
        subject=row.get('subject','')
        if row.get('family') in ('inventory','abilities'):
            prefix='I' if row['family']=='inventory' else 'S'
            parent=self.rows.get(f"{prefix}{row['record_id']:03d}.name",{})
            subject=parent.get('canonical_french') or parent.get('french') or subject
        subject=re.sub(r'<ICON:[0-9A-Fa-f]+>','',subject).strip()
        if row.get('family') in ('credits','intro'):
            screen='crédits de fin, tuiles idx4' if row.get('family')=='credits' else 'intro, tuiles idx3'
            limit=CREDITS_LINE_MAX if row.get('family')=='credits' else INTRO_LINE_MAX
            self.meta.configure(text=f"{CATEGORIES[row['family']]} · {screen} · {limit} caractères maximum par ligne\n{row['id']} · police de tuiles d'origine, pas d'alignement japonais\nAnglais d'origine : {en_ref}",justify='left',anchor='w',wraplength=700)
        else:
            alignment={'tilemap_index':'lié par table de tuiles','record_pointer':'lié par table','observed':'lu en jeu','same_offset_candidate':'à vérifier','same_start_candidate':'même départ, à vérifier','none':'non aligné'}.get(row['jp_alignment'],row['jp_alignment'])
            self.meta.configure(text=f"{CATEGORIES.get(row.get('category','dialogues'))} · {subject+' · ' if subject else ''}{field} · {role}\n{row['id']} · ROM {row['offset']:06X} · Japonais : {alignment}",justify='left',anchor='w',wraplength=700)
        self.loading=False;self.check()

    def open_project(self,path):
        contents=Path(path).read_bytes();project=json.loads(contents.decode('utf-8'))
        if project.get('format')!='thg-fr-dialogs-1':raise ValueError('Format de projet incompatible.')
        thg_audit49.attach(project)
        thg_audit55.attach(project)
        thg_audit56.attach(project)
        self.project=None;self.current=None;self.query.set('');self.category.set('Toutes les catégories')
        self.filter.set('Tous');self.field_filter.set('Tous les champs');self.role_filter.set('Tous les rôles')
        self.project=project;self.path=Path(path);self.rows={e['id']:e for e in project['entries']+project.get('assets',[])}
        self.loaded_hash=hashlib.sha256(contents).hexdigest()
        self.dirty=False;self.root.title('Treasure Hunter G — Atelier français')
        self.category_changed()
        first=next((e['id'] for e in project['entries'] if e['french']),project['entries'][0]['id'])
        self.tree.selection_set(first);self.tree.see(first);self.select()

    def allow_discard(self):
        if not self.dirty:return True
        answer=messagebox.askyesnocancel('Modifications','Enregistrer les modifications avant de continuer ?')
        if answer is None:return False
        if answer:return self.save()
        return True

    def open_dialog(self):
        if not self.allow_discard():return
        path=filedialog.askopenfilename(filetypes=[('Projet JSON','*.json')])
        if path:
            try:self.open_project(path)
            except (ValueError,KeyError,OSError) as exc:messagebox.showerror('Projet',str(exc))

    def save(self):
        if not self.project:return False
        self.stash()
        try:
            if self.loaded_hash is not None and self.path.exists() and hashlib.sha256(self.path.read_bytes()).hexdigest()!=self.loaded_hash:
                raise OSError('Le projet a changé depuis son ouverture. Utilisez « Enregistrer sous » pour conserver vos retouches dans un autre fichier avant de les fusionner.')
            # Atomic replacement keeps the last saved project intact if writing fails.
            temporary=self.path.with_suffix('.json.tmp')
            contents=json.dumps(self.project,ensure_ascii=False,indent=2).encode('utf-8')
            temporary.write_bytes(contents)
            temporary.replace(self.path)
            self.loaded_hash=hashlib.sha256(contents).hexdigest()
            self.dirty=False;self.root.title('Treasure Hunter G — Atelier français');self.refresh();return True
        except OSError as exc:messagebox.showerror('Enregistrement',str(exc));return False

    def save_as(self):
        path=filedialog.asksaveasfilename(defaultextension='.json',filetypes=[('Projet JSON','*.json')],initialfile='projet_fr_retouche.json')
        if not path:return False
        if self.rom_path.get() and Path(path).resolve()==Path(self.rom_path.get()).resolve():
            messagebox.showerror('Enregistrement','Le projet doit être distinct de la ROM source.');return False
        previous_path,previous_hash=self.path,self.loaded_hash
        self.path=Path(path);self.loaded_hash=None
        if self.save():return True
        self.path,self.loaded_hash=previous_path,previous_hash;return False

    def set_rom(self,path,quiet=False):
        """Load only the exact US translation base; JP is selected separately as IPS source."""
        base=None;error=None
        try:
            base=thg_bases.identify_path(path)
        except (ValueError,OSError) as exc:
            error=str(exc)
        if error is None and base is not None and base['key']=='us':
            try:
                _,self.rom=load_rom(path)
                self.font=french_font(self.rom)
            except (ValueError,OSError) as exc:
                error=str(exc);base=None
        else:
            self.rom=None;self.font=None
        accepted=error is None and self.rom is not None
        if not accepted:self.rom=None;self.font=None
        self.base=base if error is None else None
        self.rom_path.set(str(path))
        text=thg_bases.describe(self.base)
        if error is not None:text+='\nFichier illisible : '+error
        text+='\nCompilation autorisée.' if accepted else '\n'+thg_bases.refusal(self.base)
        self.base_info.set(text)
        self.update_export_states()
        self.check()
        if not accepted and not quiet:
            messagebox.showerror('Base de ROM incompatible','ROM illisible : '+error if error is not None else thg_bases.refusal(self.base))

    def update_export_states(self):
        us_ready=self.rom is not None and self.base is not None and self.base.get('key')=='us'
        jp_ready=self.jp_base is not None and self.jp_base.get('key')=='jp' and bool(self.rom_path_jp.get())
        self.export_button.configure(state='normal' if us_ready else 'disabled')
        self.export_us_rom_button.configure(state='normal' if us_ready else 'disabled')
        jp_state='normal' if us_ready and jp_ready else 'disabled'
        self.export_jp_button.configure(state=jp_state)
        self.export_jp_rom_button.configure(state=jp_state)

    def choose_rom(self):
        path=filedialog.askopenfilename(filetypes=[('ROM ou ZIP','*.sfc *.smc *.zip'),('Tous','*.*')])
        if path:self.set_rom(path)

    def choose_japanese_rom(self):
        path=filedialog.askopenfilename(filetypes=[('ROM japonaise ou ZIP','*.sfc *.smc *.zip'),('Tous','*.*')])
        if not path:return
        self.jp_base=None
        self.rom_path_jp.set('')
        self.update_export_states()
        try:
            base=thg_bases.identify_path(path)
            if base is None or base['key']!='jp':
                raise ValueError('Le fichier choisi ne correspond pas à la ROM japonaise originale reconnue.')
            load_rom(path,True)
        except (ValueError,OSError) as exc:
            messagebox.showerror('ROM japonaise incompatible',str(exc));return
        self.jp_base=base
        self.rom_path_jp.set(str(path))
        self.update_export_states()

    def export_as(self,kind):
        extensions={'us_ips':('.ips','treasure_hunter_fr_us.ips'),
                    'us_rom':('.sfc','treasure_hunter_fr_us.sfc'),
                    'jp_ips':('.ips','treasure_hunter_fr_jp.ips'),
                    'jp_rom':('.sfc','treasure_hunter_fr_jp.sfc')}
        if kind not in extensions:
            messagebox.showerror('Export','Type d’export inconnu : '+str(kind));return
        if self.rom is None or self.base is None or self.base.get('key')!='us':
            messagebox.showinfo('ROM américaine','Choisissez d’abord la ROM américaine exacte (base US).');return
        us_path=self.rom_path.get()
        try:
            current_us_base=thg_bases.identify_path(us_path)
            if current_us_base is None or current_us_base['key']!='us':
                self.set_rom(us_path,quiet=True)
                raise ValueError(thg_bases.refusal(self.base))
            _,current_us_rom=load_rom(us_path)
            if current_us_rom!=self.rom:
                raise ValueError('La ROM américaine a changé depuis son chargement. Rechargez-la avant l’export.')
        except (ValueError,OSError) as exc:
            messagebox.showerror('ROM américaine',str(exc));return

        jp_path=self.rom_path_jp.get()
        jp_base=None;jp_header=None;jp_rom=None
        if kind.startswith('jp_'):
            try:
                jp_base=thg_bases.identify_path(jp_path) if jp_path else None
                if jp_base is None or jp_base['key']!='jp':
                    raise ValueError('Choisissez la ROM japonaise originale exacte avant cet export.')
                jp_header,jp_rom=load_rom(jp_path,True)
            except (ValueError,OSError) as exc:
                self.jp_base=None
                self.rom_path_jp.set('')
                self.update_export_states()
                messagebox.showerror('ROM japonaise',str(exc));return

        if not self.save():return
        extension,initial=extensions[kind]
        if kind.endswith('_ips'):
            path=filedialog.asksaveasfilename(defaultextension=extension,filetypes=[('Patch IPS','*.ips')],initialfile=initial)
        else:
            path=filedialog.asksaveasfilename(defaultextension=extension,filetypes=[('ROM SNES','*.sfc')],initialfile=initial)
        if not path:return
        try:
            source_paths={self.path.resolve(),Path(us_path).resolve()}
            if jp_path:source_paths.add(Path(jp_path).resolve())
            output=Path(path).resolve()
            report_path=Path(path).with_suffix('.build.json').resolve() if kind.endswith('_ips') else None
            if output in source_paths or (report_path and report_path in source_paths) or report_path==output:
                raise ValueError('La sortie et son rapport doivent être distincts des sources.')

            result,report=build_project(self.rom,self.project)
            if kind=='us_ips':
                payload=make_ips(self.rom,result)
                from thg_project import apply_ips
                if apply_ips(self.rom,payload)!=result:raise ValueError('Vérification IPS US échouée.')
                report['us_export']=dict(base_sha256=self.base['sha256'],source_size=len(self.rom),
                    target_size=len(result),ips_sha256=hashlib.sha256(payload).hexdigest(),
                    verification='réapplication identique à la ROM française finale, octet pour octet')
            elif kind=='us_rom':
                payload=rom_payload_with_header(us_path,result,False)
            elif kind=='jp_ips':
                payload=make_ips(jp_rom,result)
                from thg_project import apply_ips
                if apply_ips(jp_rom,payload)!=result:raise ValueError('Vérification IPS JP échouée.')
                report['japanese_export']=dict(base_sha256=jp_base['sha256'],source_size=len(jp_rom),
                    target_size=len(result),ips_sha256=hashlib.sha256(payload).hexdigest(),
                    verification='réapplication identique à la ROM française finale, octet pour octet')
            else:
                payload=jp_header+result

            Path(path).write_bytes(payload)
            if report_path:report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
            messagebox.showinfo('Export terminé',f'{kind}: fichier créé ({len(payload):,} octets).')
        except (ValueError,KeyError,IndexError,OSError) as exc:
            messagebox.showerror('Export',str(exc))

    def export(self):
        return self.export_as('us_ips')

    def close(self):
        if self.allow_discard():self.root.destroy()


if __name__=='__main__':
    root=tk.Tk();Editor(root);root.mainloop()
