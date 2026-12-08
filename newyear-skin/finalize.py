"""Builds both New Year skins and the preview images.

Usage: python3 finalize.py <original_skin.png>
"""
import sys
from PIL import Image

import generate
import render3d


def back_skin(im):
    """Re-maps the texture so that render3d draws the back of the character."""
    tmp = im.copy()
    pairs = [
        # front  <- flipped back
        ((8, 8, 8, 8), (24, 8, 8, 8)), ((40, 8, 8, 8), (56, 8, 8, 8)),
        ((20, 20, 8, 12), (32, 20, 8, 12)), ((20, 36, 8, 12), (32, 36, 8, 12)),
        ((44, 20, 4, 12), (52, 20, 4, 12)), ((44, 36, 4, 12), (52, 36, 4, 12)),
        ((36, 52, 4, 12), (44, 52, 4, 12)), ((52, 52, 4, 12), (60, 52, 4, 12)),
        ((4, 20, 4, 12), (12, 20, 4, 12)), ((4, 36, 4, 12), (12, 36, 4, 12)),
        ((20, 52, 4, 12), (28, 52, 4, 12)), ((4, 52, 4, 12), (12, 52, 4, 12)),
        # right side <- flipped left side
        ((0, 8, 8, 8), (16, 8, 8, 8)), ((32, 8, 8, 8), (48, 8, 8, 8)),
        ((16, 20, 4, 12), (28, 20, 4, 12)), ((16, 36, 4, 12), (28, 36, 4, 12)),
        ((40, 20, 4, 12), (48, 20, 4, 12)), ((40, 36, 4, 12), (48, 36, 4, 12)),
        ((40, 52, 4, 12), (32, 52, 4, 12)), ((56, 52, 4, 12), (48, 52, 4, 12)),
        ((0, 20, 4, 12), (8, 20, 4, 12)), ((0, 36, 4, 12), (8, 36, 4, 12)),
        ((24, 52, 4, 12), (16, 52, 4, 12)), ((0, 52, 4, 12), (8, 52, 4, 12)),
    ]
    for dst, src in pairs:
        piece = im.crop((src[0], src[1], src[0] + src[2], src[1] + src[3]))
        tmp.paste(piece.transpose(Image.FLIP_LEFT_RIGHT), (dst[0], dst[1]))
    return tmp


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'original.png'
    generate.load(src)
    for name in generate.VARIANTS:
        generate.build(name).save(f'holo_newyear_{name}.png')
        print('written holo_newyear_%s.png' % name)

    orig = Image.open(src).convert('RGBA')
    blue = Image.open('holo_newyear_blue.png').convert('RGBA')
    red = Image.open('holo_newyear_red.png').convert('RGBA')

    render3d.presentation(
        [orig, blue, red, back_skin(blue), back_skin(red)],
        ['ОРИГИНАЛ', 'СИНИЙ · ПЕРЕД', 'КРАСНЫЙ · ПЕРЕД',
         'СИНИЙ · СПИНА', 'КРАСНЫЙ · СПИНА'],
        'preview.png', scale=7,
    )
    print('written preview.png')
