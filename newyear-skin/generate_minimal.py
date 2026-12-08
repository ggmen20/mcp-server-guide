"""Минимальная новогодняя версия скина: оригинал + шарф (+ шапка по желанию).

Всё, что было в исходном скине, остаётся на месте: лицо, волосы, куртка,
клетчатые штаны, ботинки. Добавляются только украшения:
  * вязаный шарф вокруг шеи со свисающим концом — рисуется и на основном слое,
    и на слое одежды, поэтому лежит поверх волос и выглядит объёмным;
  * по флагу --hat — красная вязаная шапка с меховой опушкой и помпоном.

Usage:
  python3 generate_minimal.py <original.png> <output.png> [--hat]
"""
import sys
from PIL import Image

WITH_HAT = '--hat' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SRC = args[0] if args else 'original.png'
OUT = args[1] if len(args) > 1 else 'holo_newyear.png'

im = Image.open(SRC).convert('RGBA')
px = im.load()

SCARF = {
    'D': (0x7e, 0x26, 0x21),   # тень
    'M': (0xa8, 0x35, 0x2f),   # основной
    'L': (0xc9, 0x4a, 0x3f),   # свет
    'H': (0xe0, 0x68, 0x5a),   # блик вязки
}
HAT = {
    'a': (0x7d, 0x1b, 0x24),
    'b': (0xa3, 0x23, 0x2c),
    'c': (0xc2, 0x36, 0x3a),
    'd': (0xdd, 0x54, 0x47),
    'W': (0xff, 0xff, 0xff),
    'v': (0xdf, 0xe6, 0xee),
    'u': (0xc5, 0xcf, 0xdb),
}


def draw(x0, y0, rows, pal):
    for dy, line in enumerate(rows):
        for dx, ch in enumerate(line):
            if ch == '.':
                continue
            x, y = x0 + dx, y0 + dy
            assert 0 <= x < 64 and 0 <= y < 64, (x, y)
            px[x, y] = (*pal[ch], 255)


# ------------------------------------------------------------------ ШАРФ
# Грудь: тело — (20,20,8,12), слой одежды — (20,36,8,12).
# Шея персонажа — 3-4 столбцы, поэтому шарф идёт по 2-5 столбцам.
FRONT = ['DMMD', 'LMHL', 'LMML']
TAIL = ['DM', 'DM', 'LM']
SIDE_R = ['DMM', 'LMM', 'LMM']     # передний край правого бока — правый столбец
SIDE_L = ['DMM', 'LMM', 'LMM']     # передний край левого бока — левый столбец
BACK = ['DMMD', 'LMML']

for y in (21, 37):                 # основной слой / слой одежды
    draw(22, y, FRONT, SCARF)      # грудь
    draw(17, y, SIDE_R, SCARF)     # правый бок
    draw(28, y, SIDE_L, SCARF)     # левый бок
    draw(34, y, BACK, SCARF)       # спина
for y in (24, 40):                 # свисающий конец
    draw(23, y, TAIL, SCARF)

# ------------------------------------------------------------------ ШАПКА
if WITH_HAT:
    band = ['aaaaaaaa', 'bccddccb', 'bccccccb']
    brim = 'vWWWWWWv'
    for x0 in (8, 0, 16, 24):          # спереди, справа, слева, сзади
        draw(x0, 8, band + [brim], HAT)
    top = ['aaaaaaaa'] + ['abbbbbba'] * 6 + ['aaaaaaaa']
    draw(8, 0, top, HAT)
    draw(11, 3, ['WW', 'Wv'], HAT)     # помпон на макушке (основной слой)
    for x0 in (40, 32, 48, 56):        # слой шапки — на пиксель толще головы
        draw(x0, 8, band + [brim], HAT)
        draw(x0, 12, ['v......v'], HAT)
    draw(40, 0, ['........',
                 '..WWWW..',
                 '..WWWW..',
                 '..vWWv..',
                 '........',
                 '........',
                 '........',
                 '........'], HAT)

im.save(OUT)
print('written', OUT)
