"""
New Year (Ded Moroz / Santa style) versions of the "holo" Minecraft skin.

The face, the sandy long hair and the plaid trousers are kept from the
original; added:
  * red knitted beanie with a white fur brim and a pom-pom
  * long winter coat with white fur collar, cuffs and hem
  * red knitted scarf
  * winter boots with fur tops
  * gold buttons on the coat

Two colourways are produced:
  holo_newyear_blue.png  - blue coat (keeps the original jacket colour)
  holo_newyear_red.png   - red coat (classic Santa / Ded Moroz)

Usage: python3 generate.py <original.png> [output_dir]
"""
import os
import sys
from PIL import Image

_SRC = None      # currently loaded original skin (PIL image)
_OPX = None      # its pixel access object


def load(src):
    """Loads the original skin that the new one is based on."""
    global _SRC, _OPX
    _SRC = Image.open(src).convert('RGBA')
    _OPX = _SRC.load()
    return _SRC

# ------------------------------------------------------------------ palette
PAL = {
    # beanie reds
    'A': '#7d1b24', 'B': '#a3232c', 'C': '#c2363a', 'D': '#dd5447',
    # fur
    'W': '#ffffff', 'w': '#f4f7fa', 'v': '#dfe6ee', 'u': '#c5cfdb',
    # neck / hand skin (the original skin tones)
    'K': '#f7cbaf', 'k': '#f0b49e',
    # boots
    'X': '#4a3328', 'x': '#3a2620', 'Z': '#4a3328',
    # gold
    'g': '#e2bd52', 'G': '#b8943a',
    # original hair tones (used for the ends of the long hair)
    'h': '#c09372', 'i': '#b5826e', 'j': '#a86d68', 'l': '#705b5a',
}

VARIANTS = {
    'blue': {
        # coat blues: 1 = darkest .. 7 = lightest
        '1': '#3b3366', '2': '#4b427a', '3': '#4e5481', '4': '#506388',
        '5': '#547791', '6': '#5f8a9f', '7': '#69a4ad',
        # scarf reds
        'S': '#8e222b', 's': '#b3302f', 't': '#cc4b41',
        # gift-wrap plaid
        'P': '#c94f4a', 'p': '#a83a3c', 'o': '#dd7364',
        # mittens
        'M': '#b3302f', 'm': '#8e222b', 'e': '#cc4b41',
    },
    'red': {
        # coat reds: 1 = darkest .. 7 = lightest
        '1': '#5c131b', '2': '#75202a', '3': '#94232c', '4': '#a3292f',
        '5': '#bc3233', '6': '#cf453c', '7': '#de5f4c',
        # green knitted scarf
        'S': '#245c3c', 's': '#2f7a52', 't': '#43996a',
        # deep green plaid
        'P': '#3f7a52', 'p': '#2b573a', 'o': '#5c9b6b',
        # mittens
        'M': '#e8dcc0', 'm': '#c9b898', 'e': '#fbf3dd',
    },
}

COAT = {
    'f': ['3456', '3456', '3455'],          # leg coat, front
    's': ['2334', '2334', '2334'],          # outer side
    'i': ['3452', '3452', '3442'],          # inner side
    'b': ['3455', '3455', '3444'],          # back
}
PLAID = {
    'f': ['PpPp', 'pPpP', 'PpPp', 'pPoP'],
    's': ['pppP', 'pPpp', 'ppPp', 'pPpp'],
    'i': ['pPpP', 'PpPp', 'pPpP', 'PpPo'],
    'b': ['pPpP', 'PpPp', 'pPpP', 'pPpP'],
}
BOOT = {
    'f': ['vWWW', 'XxxX', 'XxxX', 'ZZZZ'],
    's': ['WWWW', 'XXxX', 'XXxX', 'ZZZZ'],
    'i': ['vWWW', 'XxxX', 'XxxX', 'ZZZZ'],
    'b': ['WWWv', 'XxxX', 'XxxX', 'ZZZZ'],
}

ARMS = [
    # right arm: front / outer / inner / back
    (44, 20, ['2354', '2354', '2464', '2354', '2354', '2464', '2354', '2354', 'WWWv', 'vWWv', 'KkkK', 'kKkK']),
    (40, 20, ['2442', '2442', '2662', '2442', '2442', '2662', '2442', '2442', 'WWWW', 'WWWW', 'KKKk', 'kkKK']),
    (48, 20, ['2332', '2332', '2442', '2332', '2332', '2442', '2332', '2332', 'vWWv', 'vWWv', 'KkkK', 'KkKk']),
    (52, 20, ['2354', '2354', '2464', '2354', '2354', '2464', '2354', '2354', 'WWWW', 'vWWv', 'KkkK', 'kKkK']),
    # left arm: front / inner / outer / back
    (36, 52, ['4532', '4532', '4642', '4532', '4532', '4642', '4532', '4532', 'vWWW', 'vWWv', 'KkkK', 'kKkK']),
    (32, 52, ['3223', '3223', '3442', '3223', '3223', '3442', '3223', '3223', 'vWWv', 'vWWv', 'KkkK', 'KkKk']),
    (40, 52, ['2442', '2442', '2662', '2442', '2442', '2662', '2442', '2442', 'WWWW', 'WWWW', 'KKKk', 'kkKK']),
    (44, 52, ['4532', '4532', '4642', '4532', '4532', '4642', '4532', '4532', 'WWWW', 'vWWv', 'KkkK', 'kKkK']),
]

LEGS = [
    (4, 20, 'f'), (0, 20, 's'), (8, 20, 'i'), (12, 20, 'b'),
    (20, 52, 'f'), (16, 52, 'i'), (24, 52, 's'), (28, 52, 'b'),
]


def build(variant, src=None):
    if src is not None or _SRC is None:
        load(src or 'original.png')
    opx = _OPX
    pal = dict(PAL)
    pal.update(VARIANTS[variant])

    new = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    npx = new.load()

    def rgba(ch):
        c = pal[ch]
        return (int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16), 255)

    def paint(x0, y0, rows, w):
        for y, row in enumerate(rows):
            assert len(row) == w, f'{variant}: map at {x0},{y0} row {y} is {len(row)}, expected {w}'
            for x, ch in enumerate(row):
                if ch != '.':
                    npx[x0 + x, y0 + y] = rgba(ch)

    def copy_rect(x0, y0, w, h):
        for y in range(h):
            for x in range(w):
                npx[x0 + x, y0 + y] = opx[x0 + x, y0 + y]

    def snow(x, y, a=205):
        npx[x, y] = (255, 255, 255, a)

    # -------------------------------------------------------------- HEAD
    # rows 4..7 stay the original eyes / cheeks / mouth / chin
    copy_rect(8, 12, 8, 4)
    paint(8, 8, [
        'AAAAAAAA',
        'ABCCCBBA',
        'BCCCCCCB',
        'vwWWWWWv',
    ], 8)
    # sides (0 = right, 16 = left) and back (24): beanie, fur brim, hair below
    for x0 in (0, 16, 24):
        copy_rect(x0, 12, 8, 4)
        paint(x0, 8, [
            'AAAAAAAA',
            'BCCCCCCB',
            'CCCCCCCC',
            'vWWWWWWv',
        ], 8)
    # crown, seen from above
    paint(8, 0, [
        'AAAAAAAA',
        'ABBBBBBA',
        'ABCCCBCA',
        'ABCDDCBA',
        'ABCDDCBA',
        'ABCCCBCA',
        'ABBBBBBA',
        'AAAAAAAA',
    ], 8)
    copy_rect(16, 0, 8, 8)      # under the chin: unchanged

    # --------------------------------------------------------- HAT LAYER
    # rows 0..3 as well -> the beanie is one pixel thicker than the head
    paint(40, 8, ['AAAAAAAA', 'ABCCCBBA', 'BCCCCCCB', 'vWWWWWWv',
                  'vW....Wv', '........', '........', '........'], 8)
    paint(32, 8, ['AAAAAAAA', 'ABCCCCCB', 'CCCCCCCC', 'WWWWWWWv',
                  'vW....W.', '........', '........', '........'], 8)
    paint(48, 8, ['AAAAAAAA', 'BCCCCCCB', 'CCCCCCCC', 'vWWWWWWW',
                  '.W....Wv', '........', '........', '........'], 8)
    paint(56, 8, ['AAAAAAAA', 'BCCCCCCB', 'CCCCCCCC', 'WWWWWWWW',
                  'vWWWWWWv', '........', '........', '........'], 8)
    # raised pom-pom on top of the beanie
    paint(40, 0, ['........', '...WW...', '..WWWW..', '..WWWW..',
                  '...WW...', '........', '........', '........'], 8)

    # -------------------------------------------------------------- BODY
    paint(20, 20, [
        '3WWKKWW3',   # 0  fur collar + neck
        '3WWWWWW3',   # 1  fur collar
        'SSSSSSSS',   # 2  scarf
        'tsssSsst',   # 3  scarf
        '32455423',   # 4  coat
        '32455423',   # 5
        '3245g423',   # 6  gold button
        '32455423',   # 7
        '3245g423',   # 8  gold button
        '32455423',   # 9
        '32444423',   # 10
        '22344322',   # 11
    ], 8)

    # back: fur collar, scarf, then the long hair falling over the coat
    copy_rect(32, 24, 8, 6)          # hair rows 4..9
    paint(32, 20, ['vWWWWWWv', 'WWWWWWWW', 'SSSSSSSS', 'tsssSsst'], 8)
    paint(32, 30, ['jihhiijl'], 8)   # soft ends of the hair
    paint(32, 31, ['34554432'], 8)
    # the original hair texture has near-black shadow pixels that read as
    # holes next to the clean coat - soften them
    for y in range(24, 30):
        for x in range(32, 40):
            r, g, b, _ = npx[x, y]
            if max(r, g, b) < 120:
                npx[x, y] = rgba('j')

    # sides of the torso
    paint(16, 20, ['vWWW', 'WWWW', 'SSSS', 'tsss',
                   '2345', '2345', '2345', '2334',
                   '2344', '2334', '2334', '2332'], 4)
    paint(28, 20, ['vWWW', 'WWWW', 'SSSS', 'ssst',
                   '5432', '5432', '5432', '4332',
                   '4432', '4332', '4332', '2332'], 4)

    # shoulders (top) and underside of the torso
    paint(20, 16, ['22222222', '33333333', 'WWWKKWWW', 'vWWKkWWv'], 8)
    paint(28, 16, ['11111111', '11111111', '11111111', '11111111'], 8)

    # -------------------------------------------------------------- ARMS
    for x0, y0, rows in ARMS:
        paint(x0, y0, rows, 4)

    # -------------------------------------------------------------- LEGS
    for x0, y0, k in LEGS:
        paint(x0, y0, COAT[k] + ['vWWW'] + PLAID[k] + BOOT[k], 4)

    # ------------------------------------------------------ SECOND LAYER
    # puffy scarf volume (the hat fluff was painted together with the hat)
    paint(20, 36, ['.vWWWWv.', '.WWWWWW.', 'SSSSSSSS', 'tsssSsst'] + ['........'] * 8, 8)
    paint(16, 36, ['vWWW', 'WWWW', 'SSSS', 'ssst'] + ['....'] * 8, 4)
    paint(28, 36, ['vWWW', 'WWWW', 'SSSS', 'tsss'] + ['....'] * 8, 4)
    paint(32, 36, ['vWWWWWWv', 'WWWWWWWW', 'SSSSSSSS', 'tsssSsst'] + ['........'] * 8, 8)
    paint(20, 32, ['........', '........', 'vWWWWWWv', 'WWWWWWWW'], 8)
    return new


if __name__ == '__main__':
    SRC = sys.argv[1] if len(sys.argv) > 1 else 'original.png'
    OUTDIR = sys.argv[2] if len(sys.argv) > 2 else '.'
    load(SRC)
    for name in VARIANTS:
        path = os.path.join(OUTDIR, f'holo_newyear_full_{name}.png')
        build(name).save(path)
        print('written', path)
