"""Table des bases SNES connues pour Treasure Hunter G.

L'identité d'une ROM est vérifiée avant tout patch : SHA256 + CRC32 + checksum
en-tête SNES (octets 0x7FDC-0x7FDD) + taille. La traduction FR est compilée sur
les tables du moteur US. La JP ne peut pas servir de base au moteur de traduction,
mais elle peut être la source d'un IPS calculé vers la ROM française finale US.
"""
import hashlib
import zipfile
import zlib
from pathlib import Path

CHECKSUM_OFFSET = 0x7FDC  # octets 0x7FDC-0x7FDD : checksum en-tête SNES.

# Empreintes réelles calculées sur work/roms/en.sfc et work/roms/jp.sfc.
BASES = {
    'us': dict(key='us',
               label='Base US — Treasure Hunter G (États-Unis) v1.0b2, seule base prise en charge par la traduction FR',
               sha256='aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b',
               crc32='41FF68C7',
               checksum='5B07',  # octets 0x7FDC-0x7FDD du dump sans en-tête.
               size=4194304),
    'jp': dict(key='jp',
               label='Base JP — Treasure Hunter G (Japon), source reconnue pour la génération IPS JP → FR',
               sha256='683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005',
               crc32='3CCEED49',
               checksum='23A8',
               size=3145728),
}

JP_REFUSAL = ('ROM japonaise reconnue : elle ne peut pas servir de base à la compilation de la '
              'traduction, car ses tables diffèrent de la base anglaise. Chargez la ROM US pour '
              'compiler le français ; sélectionnez ensuite cette ROM JP séparément pour générer '
              'un IPS JP → FR.')
UNKNOWN_REFUSAL = ('Base non reconnue : compilation refusée. Cette ROM ne correspond à aucune '
                   'base connue (aucune correspondance SHA256 / CRC32 / checksum en-tête 0x7FDC) : '
                   'fichier modifié, autre jeu ou image invalide. Seule la base US est acceptée.')


def identify(rom_bytes):
    """Retourne la base connue correspondant à l'image ROM (SHA256 + CRC32 + checksum
    en-tête + taille), ou None si aucune base connue ne correspond."""
    if rom_bytes is None:
        return None
    rom_bytes = bytes(rom_bytes)
    if len(rom_bytes) < CHECKSUM_OFFSET + 2:
        return None
    sha = hashlib.sha256(rom_bytes).hexdigest()
    crc = format(zlib.crc32(rom_bytes), '08X')
    checksum = rom_bytes[CHECKSUM_OFFSET:CHECKSUM_OFFSET + 2].hex().upper()
    for base in BASES.values():
        if (len(rom_bytes) == base['size'] and base['sha256'] == sha
                and base['crc32'] == crc and base['checksum'] == checksum):
            return base
    return None


def read_image(path):
    """Octets de l'image ROM sans en-tête : fichier .sfc/.smc direct ou ZIP contenant
    exactement une ROM ; l'en-tête de 512 octets est retiré s'il est présent."""
    path = Path(path)
    if path.suffix.lower() == '.zip':
        with zipfile.ZipFile(path) as archive:
            names = [n for n in archive.namelist() if n.lower().endswith(('.sfc', '.smc'))]
            if len(names) != 1:
                raise ValueError('Le ZIP doit contenir exactement une ROM.')
            raw = archive.read(names[0])
    else:
        raw = path.read_bytes()
    return raw[512:] if len(raw) % 0x8000 == 512 else raw


def identify_path(path):
    """identify() appliqué au fichier ROM (ou ZIP) indiqué en argument."""
    return identify(read_image(path))


def refusal(base):
    """Message de refus en français : base JP explicite, toute autre base inconnue."""
    if base is not None and base['key'] == 'jp':
        return JP_REFUSAL
    return UNKNOWN_REFUSAL


def describe(base):
    """Description lisible de l'identité : base reconnue (ou inconnue) + les 3 empreintes."""
    if base is None:
        return ('Base inconnue : aucune des bases connues (US, JP) ne correspond à cette ROM '
                '(SHA256, CRC32, checksum en-tête 0x7FDC-0x7FDD et taille vérifiés).')
    return (f"Base reconnue : {base['label']}\n"
            f"SHA256 : {base['sha256']}\n"
            f"CRC32 : {base['crc32']}\n"
            f"Checksum en-tête (0x7FDC-0x7FDD) : {base['checksum']}\n"
            f"Taille : {base['size']} octets")
