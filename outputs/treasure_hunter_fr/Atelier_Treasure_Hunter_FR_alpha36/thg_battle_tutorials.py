"""Explicit event-0E00 combat tutorials, outside the event-0F catalog.

Only guarded roots are admitted; this is not a general event-0E scanner.
The native combat balloon has two visible lines, including one-line EN slots.
"""
import hashlib
from thg_codec import Decoder

SOURCES = ((195232, 20, '8a010d30440e00', 'a9c86f27b0404f4c41715966d342a3c3c54fc569ee5edda7fd999b53e67efba1'), (195259, 17, '8a010d30440e00', '3e0ba10968c5bef6b8c6e4a7379d4c574e7c86c2bc18ff5b0d6b68d42b8ad393'), (195283, 31, '8a010d30440e00', '9477ccb9aef93620aabe9ad60e1e9740df173eb5706a697ab630cf09de16def6'), (195321, 24, '8a010d30440e00', 'f931e3145ac5a40623980c1fc5127230ebd15dc94b683d556686efb33df73658'), (195352, 35, '8a010d30440e00', '9522586f78b670ba332a1cf73ec920b3026d291744afafb269894f41a5a36b25'), (195394, 30, '8a010d30440e00', '29445cb99a8193a648dc5ed8a6f0433073b0f0ba6522ebadf51514e814358a30'), (195431, 44, '8a010d30440e00', '8e2a9a569936506e9f0da56154a29aaaec52dbf1f4f24f4df6429ef54f9b30b0'), (195482, 36, '8a010d30440e00', '8c5c0803e97c9050f2fe8bdcf29dc6c97d017fe922b6d31e2009bb5f7e3791b1'), (195525, 22, '8a010d30440e00', 'faad8139a5f117a1fc5fb2a2e4ace06ae203f4d264ee010493ca0dc1658bb844'), (195554, 17, '8a010d30440e00', 'abb269ff0ce22a6b503d5096155adaf735cce3aa9a6edd4abbc71c868fc36f69'), (195578, 36, '8a010d30440e00', '80433b4ceda09ccf1e197a0e433c0330d0e3ad44448178c428bd73c278200c2b'), (195621, 30, '8a010d30440e00', '3c21820da00a67fbc8cc0b1bb86708068eb4e14b7490e98f91f315acebfb38ce'), (195658, 24, '8a010d30440e00', '9ca0ce69327d5e4508057b5d47c2f7f4fb37bab2f00afdf1b7f1915ee24853c7'), (195689, 42, '8a010d30440e00', '8b3783282d97312d47a0b81472c2cb65dd046e71045eeaeb7b1fbbd023b2cc34'), (195738, 29, '8a010d30440e00', 'd3f6df25d23044ad8a849299aa02ae90ca06cd0f365790d3c3404c05693e7e52'), (195774, 37, '8a010d30440e00', 'f64ca007d05c88312c6506509a2820dd263a0bd600f3dcb9975a83232e50215e'), (195818, 29, '8a010d30440e00', '1c32c317b51bab24e953c03e04ad5a2d90e85d9c8939948e5d2d8b3767638583'), (195854, 36, '8a010d30440e00', 'e6027f8197fd30c78623fdcb59bcf5761555bd908eba2bbc2732db2c12b8b22c'), (195897, 32, '8a010d30440e00', '026d628fd591cf099daa0dd2a87ff2cf79469ee79b290053edf66373180afe5f'), (195936, 30, '8a010d30440e00', '06dd420d4bef7005166a36ea0d9f0236efc36199d547a61b316401d958d20d00'), (195971, 37, '0d90040e00', '63e9811996bdc6e439337f47f07748fa439fbf219db5ac5486e3f4e70f816922'), (196015, 38, '8a010d30440e00', '2f78837e2421501c720714e5eccb876984c0fb62a186c9c3ac0025ad10613778'), (196060, 41, '8a010d30440e00', '96b8ee00936ecf7a3dd6bd3194fd47a79481c2aab99b38dc0b4f401fef0b28d2'), (196108, 42, '8a010d30440e00', 'baf6748224366514585761f5e73fbf89e63de92210565c5a941eaa8ba94f897c'), (196157, 31, '8a010d30440e00', 'b7746dad3623e1d4260bd16e1330040343c49790d388bc1a3c33c0f433bbbaaf'), (196195, 36, '8a010d30440e00', '901dfc6af0054b165e1ff58582a71e1d3c3a7fe3eba78dd761b5184503c06fdd'), (196238, 41, '8a010d30440e00', '35b1d12fe2ff352e6a098012d5aafd8ff8f6f3c61d9cc83362f722de96ff26ca'), (196286, 37, '8a010d30440e00', '874b031f9ad134ffd676091ee751fa6d2304e853eaf68f56c36804c4f09309b6'), (196330, 36, '8a010d30440e00', '952bae3988aec3fee8f5562bfd5726aa732f8ffd9d18e3a932d4f513dba50fbf'), (196373, 52, '8a010d30440e00', 'c046e8fc4dd68f6a86ac6b4a2345b6f194f42865b4a99aaa49a0cd39f5c50bf4'))
OFFSETS = frozenset(row[0] for row in SOURCES)
IDS = frozenset(f'D{offset:06X}' for offset in OFFSETS)


def entries(rom):
    decoder=Decoder(rom);result=[]
    for start,length,header,signature in SOURCES:
        prefix=bytes.fromhex(header);raw=rom[start:start+length]
        if rom[start-len(prefix):start]!=prefix or hashlib.sha256(raw).hexdigest()!=signature:
            raise ValueError('Source du conseil de combat incompatible : '+hex(start))
        decoded=decoder.decode(start)
        if decoded['length']!=length or decoded['terminator']!=255 or decoded['opaque']:
            raise ValueError('Structure du conseil de combat incompatible.')
        result.append(dict(id=f'D{start:06X}',offset=start,length=length,raw_hex=raw.hex(),
                           english=decoded['text'],references=decoded['refs'],controls=decoded['controls'],
                           confidence='guarded_script_header',japanese='',jp_alignment='none',jp_raw_hex='',
                           french='',status='todo',note='Conseil de combat, événement0E00 : deux lignes visibles, 216 pixels par ligne. Référence japonaise prioritaire.',
                           category='tutorials',kind='dialog',family='battle_tutorials'))
    return result


def japanese_header_matches(rom,start):
    for offset,_,header,_ in SOURCES:
        if offset==start:
            raw=bytes.fromhex(header)
            return rom[start-len(raw):start]==raw
    return False
