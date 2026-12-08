"""Собирает все версии скина и превью.

Выходные файлы:
  holo_newyear.png            — минимальная версия: оригинал + шарф
  holo_newyear_with_hat.png   — то же + шапка
  holo_newyear_full_blue.png  — «полная» переделка в синей шубе
  holo_newyear_full_red.png   — «полная» переделка в красной шубе
  preview.png                 — превью минимальных версий
  preview_full.png            — превью полных версий

Usage: python3 finalize.py <original.png>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

import generate
import generate_minimal
import render

FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def views(im):
    return [render.front_view(im), render.back_view(im), render.side_view(im)]


def sheet(images, labels, path, scale=9, pad=14, bg=(24, 26, 32, 255)):
    """Каждый скин — три плоских вида (спереди, сзади, сбоку) с подписью."""
    tile_w = (16 + 3 + 16 + 3 + 8) * scale
    tiles = []
    for im in images:
        f, b, s = views(im)
        t = Image.new('RGBA', (16 + 3 + 16 + 3 + 8, 32), (0, 0, 0, 0))
        t.alpha_composite(f, (0, 0))
        t.alpha_composite(b, (19, 0))
        t.alpha_composite(s, (38, 0))
        tiles.append(t.resize((tile_w, 32 * scale), Image.NEAREST))

    font = ImageFont.truetype(FONT, max(13, scale * 2))
    label_h = max(13, scale * 2) + 12
    W = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    H = tiles[0].height + label_h + pad * 2
    canvas = Image.new('RGBA', (W, H), bg)
    draw = ImageDraw.Draw(canvas)
    x = pad
    for t, label in zip(tiles, labels):
        canvas.alpha_composite(t, (x, pad))
        tw = draw.textlength(label, font=font)
        draw.text((x + (t.width - tw) / 2, H - pad - label_h + 4), label,
                  font=font, fill=(226, 232, 240, 255))
        x += t.width + pad
    canvas.save(path)
    print('written', path)


def minimal(src, out, hat=False):
    """generate_minimal.py вызывается как модуль: подменяем аргументы."""
    argv = sys.argv
    sys.argv = ['generate_minimal.py', src, out] + (['--hat'] if hat else [])
    try:
        import importlib
        importlib.reload(generate_minimal)
    finally:
        sys.argv = argv


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'original_holo.png'

    minimal(src, 'holo_newyear.png')
    minimal(src, 'holo_newyear_with_hat.png', hat=True)

    generate.load(src)
    for name in generate.VARIANTS:
        generate.build(name).save(f'holo_newyear_full_{name}.png')
        print('written holo_newyear_full_%s.png' % name)

    orig = Image.open(src).convert('RGBA')
    scarf = Image.open('holo_newyear.png').convert('RGBA')
    hat = Image.open('holo_newyear_with_hat.png').convert('RGBA')
    blue = Image.open('holo_newyear_full_blue.png').convert('RGBA')
    red = Image.open('holo_newyear_full_red.png').convert('RGBA')

    sheet([orig, scarf, hat],
          ['ОРИГИНАЛ', '+ ШАРФ (основной)', '+ ШАРФ И ШАПКА'],
          'preview.png', scale=11)
    sheet([orig, blue, red],
          ['ОРИГИНАЛ', 'ПОЛНАЯ · СИНЯЯ', 'ПОЛНАЯ · КРАСНАЯ'],
          'preview_full.png', scale=8)
