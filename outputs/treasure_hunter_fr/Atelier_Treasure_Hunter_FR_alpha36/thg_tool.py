"""Treasure Hunter G EN v1.0b2: lossless research extractor and bounded editor.
Python 3.10+, standard library only. Offsets exclude copier headers.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct

SOURCE_SHA256 = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
GLYPHS = {**{i: chr(i + 47) for i in range(0x12, 0x2c)},
          **{i: chr(i + 53) for i in range(0x2c, 0x46)},
          0x11: ' ', 0x46: "'", 0x47: '.', 0x48: ',', 0x4b: '-'}
REVERSE = {v: k for k, v in GLYPHS.items()}
TABLES = [(0x300000 + n * 0x2000, 'dictionary', op)
          for n, op in enumerate((0xfd, 0xfb, 0xfa, 0xf9))]
TABLES += [(0x308000 + n * 0x8000, 'fragment', 0xf7 - n) for n in range(11)]


def read_rom(path):
    raw = Path(path).read_bytes()
    header = raw[:512] if len(raw) % 0x8000 == 512 else b''
    data = raw[len(header):]
    if hashlib.sha256(data).hexdigest() != SOURCE_SHA256:
        raise ValueError('ROM source inconnue : utiliser exactement la version EN v1.0b2 fournie.')
    return header, data


def decode(raw):
    # Unknown bytes remain explicit. This is a byte view, not a control-code parser.
    return ''.join(GLYPHS.get(v, f'<{v:02X}>') for v in raw)


def encode(text):
    result = bytearray()
    while text:
        m = re.match(r'<([0-9A-Fa-f]{2})>', text)
        if m:
            result.append(int(m[1], 16))
            text = text[4:]
        else:
            if text[0] not in REVERSE:
                raise ValueError(f'Caractère non pris en charge : {text[0]!r}. Accents non implantés.')
            result.append(REVERSE[text[0]])
            text = text[1:]
    if 0xff in result:
        raise ValueError('FF est réservé au terminateur.')
    return bytes(result)


def extract(data):
    entries = []
    for base, kind, opcode in TABLES:
        bank = base & ~0x7fff
        pointers = struct.unpack_from('<255H', data, base)
        for index, ptr in enumerate(pointers):
            if ptr == 0xffff:
                continue
            offset = bank + ptr - 0x8000
            if not (base + 510 <= offset < bank + 0x8000):
                raise ValueError(f'Pointeur invalide : {base:06X}/{index:02X}')
            end = data.find(b'\xff', offset, bank + 0x8000)
            if end < 0:
                raise ValueError('Terminateur manquant')
            raw = data[offset:end]
            entries.append(dict(id=f'{opcode:02X}:{index:02X}', kind=kind,
                                pointer_offset=base + index * 2, offset=offset,
                                length=len(raw), raw_hex=raw.hex(),
                                source=decode(raw), french='', status='todo'))
    return dict(format='thg-fr-research-1', source_sha256=SOURCE_SHA256,
                warning='Vue octet provisoire ; fragments et mots, pas encore des dialogues complets.',
                entries=entries)


def build(data, catalog):
    canonical = extract(data)
    if catalog.get('format') != canonical['format'] or catalog.get('source_sha256') != SOURCE_SHA256:
        raise ValueError('Format ou empreinte du catalogue incorrect.')
    original = {e['id']: e for e in canonical['entries']}
    rows = catalog['entries']
    if len(rows) != len(original) or {e['id'] for e in rows} != set(original):
        raise ValueError('Identifiants manquants ou dupliqués.')
    result = bytearray(data)
    writes = {}
    changed = 0
    for row in rows:
        ref = original[row['id']]
        for key in ('kind', 'pointer_offset', 'offset', 'length', 'raw_hex', 'source'):
            if row.get(key) != ref[key]:
                raise ValueError(f"Métadonnée modifiée : {row['id']}/{key}")
        old = bytes.fromhex(ref['raw_hex'])
        raw = encode(row['french']) if row.get('french') else old
        if raw != old and any(v not in GLYPHS for v in old):
            raise ValueError(f"{row['id']} : entrée avec commandes ; édition bloquée tant que leur grammaire n'est pas vérifiée.")
        # Exact byte length avoids moving FF and preserves all entry boundaries.
        if len(raw) != len(old):
            raise ValueError(f"{row['id']} : {len(raw)} octets, attendu {len(old)}. Relocalisation non implantée.")
        # Until the engine's full control grammar is known, reject changes to opaque bytes.
        if [(i, v) for i, v in enumerate(raw) if v not in GLYPHS] != [(i, v) for i, v in enumerate(old) if v not in GLYPHS]:
            raise ValueError(f"{row['id']} : modification de codes opaques interdite.")
        for i, value in enumerate(raw):
            p = ref['offset'] + i
            if p in writes and writes[p] != value:
                raise ValueError(f'Entrées partagées incompatibles à {p:06X}')
            writes[p] = value
        changed += raw != old
    for p, value in writes.items():
        result[p] = value
    return bytes(result), changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    ex = sub.add_parser('extract'); ex.add_argument('rom'); ex.add_argument('catalog')
    bu = sub.add_parser('build'); bu.add_argument('rom'); bu.add_argument('catalog'); bu.add_argument('output')
    args = parser.parse_args()
    try:
        header, data = read_rom(args.rom)
        if args.command == 'extract':
            catalog = extract(data)
            Path(args.catalog).write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding='utf-8')
            print(f"{len(catalog['entries'])} entrées extraites.")
        else:
            if Path(args.output).resolve() in (Path(args.rom).resolve(), Path(args.catalog).resolve()):
                raise ValueError('La sortie doit être un nouveau fichier.')
            catalog = json.loads(Path(args.catalog).read_text(encoding='utf-8'))
            result, count = build(data, catalog)
            Path(args.output).write_bytes(header + result)
            print(f'{count} entrées modifiées. ROM de recherche, non validée en émulateur.')
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f'Erreur : {exc}\n')


if __name__ == '__main__':
    main()
