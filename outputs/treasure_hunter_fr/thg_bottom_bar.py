"""Barre d'action du bas : « PV » à la place de « HP ».

La barre d'action (modèle DF9BB2 ligne 2, cellules c8/c9) affiche « HP » avec
les tuiles page0 0x140 (H) et 0x141 (P). Le moteur écrit les mêmes indices en
exploration comme en bataille : seule la police CHR change, le tilemap reste
intact, donc le repassage est visible aux deux endroits.

  * tuile 0x140 := copie de 0x141  -> le P natif en relief épais
  * tuile 0x141 := copie de 0x1D6  -> le V natif en relief épais

Le V (0x1D6) est un glyphe de police authentique du bloc page0 n=0xD0..0xDF
(R/U/A/2/I/0/V/M/Q/1/5/…/L/E), non référencé par le template DF9BB2 ni par
aucun dump VRAM runtime ; la copie (la source n'est pas déplacée) laisse 0x1D6
octet-pour-octet identique.

Sécurité démontrée avant adoption (research/reports/labels_hors_panneau_audit32.json) :
CHR 0x140/0x141 runtime == statique en exploration (frame 53500, alpha31) et en
bataille (frame 53810, alpha29) ; ces tuiles ne sont référencées que par la
barre du bas (exploration et bataille) ; le panneau de statut ne les utilise
pas ; alpha31 les laisse identiques à l'anglais. Preuve native du candidat :
barre d'exploration « PV 62/62 », barre de portraits « PV », panneau inchangé,
frame 53500 (run work/emulation/bottom_bar_pv32_53500_dump).

Activé par le drapeau projet `bottom_bar_pv` (projet_fr.json) ; absent ou faux
= construction identique à avant (régressions alpha30/31 préservées).
"""
import struct

T_H, T_P, T_V_SRC = 0x40, 0x41, 0xD6  # indices tuiles page0 (carte = 0x100+n)


def validate(f0, tilemap):
    """Préconditions démontrées sur la base EN et alpha31 (voir docstring)."""
    if f0[T_H*16:(T_H+1)*16] == f0[T_P*16:(T_P+1)*16]:
        raise ValueError('Barre du bas : tuiles 0x140 et 0x141 identiques (H/P attendu).')
    if not any(f0[T_V_SRC*16:(T_V_SRC+1)*16]):
        raise ValueError('Barre du bas : la tuile source du V (0x1D6) est vide.')
    for cell, tile in ((8, 0x140), (9, 0x141)):
        word = struct.unpack_from('<H', tilemap, 2*64 + cell*2)[0]
        if (word & 1023) != tile:
            raise ValueError(f'Barre du bas : la cellule c{cell} du modèle ne référence pas 0x{tile:03X}.')


def repaint(f0):
    """Repeint « PV » dans le tampon f0 décompressé (en place)."""
    p = bytes(f0[T_P*16:(T_P+1)*16])          # P natif (lire avant écrasement !)
    v = bytes(f0[T_V_SRC*16:(T_V_SRC+1)*16])  # V natif
    f0[T_H*16:(T_H+1)*16] = p                 # emplacement H -> P
    f0[T_P*16:(T_P+1)*16] = v                 # emplacement P -> V
    return f0