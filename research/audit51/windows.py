"""Find bounded event windows with identical headers in the reference ROMs."""
import json
from pathlib import Path
import sys
tool = Path('outputs/treasure_hunter_fr')
sys.path.insert(0, str(tool))
from thg_codec import load_rom, Decoder, japanese_view, encode

en = load_rom(sys.argv[1])[1]
jp = load_rom(sys.argv[2], True)[1]
decoder = Decoder(en)
project = json.loads((tool / 'projet_fr.json').read_bytes())
catalog = project['entries'] + project['assets']
headers = {}
for row in json.loads((tool / 'audit_sources49.json').read_bytes()):
    if row['subject'] not in ('événement 0e00', 'événement 0e01'):
        continue
    start = row['offset']
    end = start + row['length']
    header = en[start-5:start]
    if header[0] != 0x0d or jp[start-5:start] != header or en[end-1] != 0xff:
        continue
    assert not any(start-5 < item['offset']+item['length'] and end > item['offset'] for item in catalog)
    assert en[start:end].hex() == row['raw_hex']
    assert decoder.decode(start)['text'] == row['english']
    assert japanese_view(jp, start)[1] == row['length'] and jp[end-1] == 0xff
    assert len(encode(row['english'])) <= 240
    headers[row['id']] = header.hex()
assert len(headers) == 35
(tool / 'audit_windows51.json').write_bytes((json.dumps(headers, indent=2)+'\n').encode())

