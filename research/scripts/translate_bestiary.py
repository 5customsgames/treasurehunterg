import json,sys,shutil
from pathlib import Path
root=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(root.resolve()))
import thg_project as p,thg_codec as c
file=root/'projet_fr.json';shutil.copyfile(file,'work/projet_fr_before_bestiary.json')
project=json.loads(file.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
# Short combat labels, full editorial names. Empty reserved slots are deliberately excluded.
data={
0:('Grenouille','Grenouille'),1:('Gren.dodo','Grenouille du sommeil'),2:('Gren.fière','Grenouille fière'),3:('Gren.force','Grenouille musclée'),
4:('Urne exil',"Urne d'exil"),5:('Urne glace','Urne de glace'),6:('Urne foud.','Urne de foudre'),7:('Urne bomb.','Urne explosive'),8:('Poup.joie','Poupée joyeuse'),9:('Poup.meur.','Poupée meurtrie'),
10:('Papi','Papi'),11:('Habalt','Habalt'),12:('Roi','Roi'),
16:('Gluant mou','Gluant rampant'),17:('Gluant feu','Gluant de feu'),18:('Gluant eau',"Gluant d'eau"),19:('Glu.Hambul','Gluant de Hambul'),
20:('Zomb.long','Zombie aux longs bras'),21:('Zomb.drain',"Zombie d'absorption"),22:('Os diaph.','Squelette diaphane'),23:('Os Zaza','Squelette de Zaza'),24:('Crâne Zaza','Crâne de Zaza'),25:('Rat explos','Rat explosif'),26:('Rat magma','Rat de lave'),27:('Ver Zaza','Rampant de Zaza'),
28:('Soldat 2','Soldat 2'),29:('Fenrir','Fenrir'),30:('Rat toupie','Rat tournoyeur'),31:('Momie mère','Momie mère'),32:('Esclavag.','Marchand d’esclaves'),33:('Manteau','Manteau'),34:('March.mort','Marchand de mort'),35:('Manteau','Manteau'),36:('Glu.tordu','Gluant tordu'),37:('Os funeste','Squelette funeste'),38:('Zomb.for.','Zombie foreur'),39:('Sans-tête','Sans-tête'),
40:('Guêpe Neji','Guêpe Nejiro'),41:('Bourdon','Guêpe bourdonnante'),42:('Ch.-s.Uron','Chauve-souris Uron'),43:('Ch.-s.or',"Chauve-souris d'or"),44:('Ch.-s.vio.','Chauve-souris violette'),45:('Méd.naufr.','Méduse dévoreuse de navires'),46:('Méd.vase','Méduse de vase'),47:('Gor.écume','Goronga écumant'),48:('Go.volcan','Goronga volcanique'),49:('Go.funeste','Goronga funeste'),
50:('Voltgoose','Voltgoose'),51:('Ver dressé','Rampant à queue dressée'),52:('Bon.sang','Bonnet sanglant'),53:('Bon.démon','Bonnet démoniaque'),54:('Lut.agoni.',"Lutin d'agonie"),55:('Frappe-feu','Knocker de feu'),56:('Frap.givre','Knocker du blizzard'),57:('Feu follet','Feu follet'),58:('Feu glacé','Feu follet glacial'),59:('Luna.glace','Lunatique de glace'),60:('Luna.drain',"Lunatique d'absorption"),61:('Spectre','Spectre étrange'),62:('Crâne mort','Crâne funeste'),63:('H.-tonneau','Homme-tonneau'),64:('H.-tonneau','Homme-tonneau'),65:('Pantin','Pantin de bois'),66:('Armure fer','Armure de fer'),67:('Homme-bête','Homme-bête'),68:('Ascète','Ascète'),
70:('Och.élec.','Ochû électrique'),71:('Och.Irudo','Ochû Irudo'),72:('Och.givre','Ochû glacial'),73:('Frankenlap','Frankenlapin'),74:('Tort.sam.','Tortue samouraï'),75:('Soldat','Soldat'),76:('Instruct.','Instructeur'),77:('Mémé chat','Mémé chat'),78:('Brigand','Brigand'),79:('Maître','Maître'),80:('Momie','Momie'),81:('Mom.givre','Momie glaciale'),82:('Ogre bombe','Ogre bombe'),83:('Ours furax','Ours furieux'),84:('Minotaure','Minotaure'),85:('Grantauros','Grantauros'),86:('Hel','Hel'),87:('Chien noir','Molosse obscur'),88:('Yéti fatal','Yéti fatal'),89:('Marionnet.','Le Marionnettiste'),90:('Calmar XXL','Calmar géant'),91:('Frankenour','Frankenours'),92:('Fenrir','Fenrir'),93:('Signifiant','Signifiant'),94:('Signifié','Signifié'),95:('Rarakyû','Dracul G Rarakyû'),96:('Colosse','Colosse'),97:('Spect.Hel','Spectre de Hel'),98:('Âme de Hel','Âme de Hel'),99:('Roi obscur','Roi obscur'),100:('Jormungand','Jormungand'),101:('Hraesvelgr','Hraesvelgr'),102:('Dév.Hambul','Dévoreur de Hambul'),103:('Cocatrice','Cocatrice'),104:('Roi obscur','Roi obscur')}
assert len(data)==101
for row in project['assets']:
 if row['family']!='battle_units':continue
 n=row['record_id']
 if n not in data:continue
 short,full=data[n];row.update(french=short,canonical_french=full,status='draft')
 note='Brouillon confronté au nom japonais ; libellé court limité à 10 octets par le moteur. Identité visuelle et rôle en combat à confirmer.'
 if n in [19,23,24,27,40,42,47,48,49,71,95,102]:note+=' Transcription de nom propre ou de famille provisoire, à harmoniser avec les dialogues.'
 if n==32:note+=' Le japonais désigne un marchand d’esclaves, et non un simple garde.'
 if n==67:note+=' Le japonais dit homme-bête, sans référence à un elfe.'
 if n==74:note+=' Le japonais dit tortue samouraï ; la référence Leonardo appartient à la version anglaise.'
 if n==79:note+=' Le japonais est le titre de maître ; ne pas confondre avec le surnom anglais Tenzu dans les dialogues.'
 if n==89:note+=' Le japonais désigne celui qui manipule ; Artemis est un choix de la version anglaise.'
 if n in [93,94]:note+=' Paire シニフィアン / シニフィエ : Signifiant / Signifié.'
 if n==95:note+=' Le japonais ララキュー est distinct du nom anglais Lady Mary ; les dialogues correspondants restent à harmoniser.'
 row['note']=row.get('note','')+' '+note
 p.validate_asset(row,rom,font)
file.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('101 noms actifs en brouillon ; 3 réservés et B069 dynamique laissés intacts.')
