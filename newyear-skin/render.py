"""Preview renderer for a 64x64 Minecraft skin: front / back / side views."""
from PIL import Image, ImageDraw

# base regions
HEAD_F, HEAD_R, HEAD_L, HEAD_B, HEAD_T, HEAD_D = (8, 8, 8, 8), (0, 8, 8, 8), (16, 8, 8, 8), (24, 8, 8, 8), (8, 0, 8, 8), (16, 0, 8, 8)
BODY_F, BODY_R, BODY_L, BODY_B, BODY_T, BODY_D = (20, 20, 8, 12), (16, 20, 4, 12), (28, 20, 4, 12), (32, 20, 8, 12), (20, 16, 8, 4), (28, 16, 8, 4)
RARM_F, RARM_R, RARM_L, RARM_B = (44, 20, 4, 12), (40, 20, 4, 12), (48, 20, 4, 12), (52, 20, 4, 12)
LARM_F, LARM_R, LARM_L, LARM_B = (36, 52, 4, 12), (32, 52, 4, 12), (40, 52, 4, 12), (44, 52, 4, 12)
RLEG_F, RLEG_R, RLEG_L, RLEG_B = (4, 20, 4, 12), (0, 20, 4, 12), (8, 20, 4, 12), (12, 20, 4, 12)
LLEG_F, LLEG_R, LLEG_L, LLEG_B = (20, 52, 4, 12), (16, 52, 4, 12), (24, 52, 4, 12), (28, 52, 4, 12)

# overlay regions (second layer)
O_HAT_F, O_HAT_R, O_HAT_L, O_HAT_B, O_HAT_T = (40, 8, 8, 8), (32, 8, 8, 8), (48, 8, 8, 8), (56, 8, 8, 8), (40, 0, 8, 8)
O_BODY_F, O_BODY_R, O_BODY_L, O_BODY_B, O_BODY_T = (20, 36, 8, 12), (16, 36, 4, 12), (28, 36, 4, 12), (32, 36, 8, 12), (20, 32, 8, 4)
O_RARM_F, O_RARM_R, O_RARM_L, O_RARM_B = (44, 36, 4, 12), (40, 36, 4, 12), (48, 36, 4, 12), (52, 36, 4, 12)
O_LARM_F, O_LARM_R, O_LARM_L, O_LARM_B = (52, 52, 4, 12), (48, 52, 4, 12), (56, 52, 4, 12), (60, 52, 4, 12)
O_RLEG_F, O_RLEG_R, O_RLEG_L, O_RLEG_B = (4, 36, 4, 12), (0, 36, 4, 12), (8, 36, 4, 12), (12, 36, 4, 12)
O_LLEG_F, O_LLEG_R, O_LLEG_L, O_LLEG_B = (4, 52, 4, 12), (0, 52, 4, 12), (8, 52, 4, 12), (12, 52, 4, 12)

ROWS = 32  # view canvas height


def _paste(dst, src, region, dx, dy):
    dst.alpha_composite(src.crop((region[0], region[1], region[0] + region[2], region[1] + region[3])), (dx, dy))


def front_view(im):
    v = Image.new('RGBA', (16, ROWS), (0, 0, 0, 0))
    # base
    _paste(v, im, HEAD_F, 4, 0)
    _paste(v, im, BODY_F, 4, 8)
    _paste(v, im, RARM_F, 0, 8)
    _paste(v, im, LARM_F, 12, 8)
    _paste(v, im, RLEG_F, 4, 20)
    _paste(v, im, LLEG_F, 8, 20)
    # overlays
    for reg, dx, dy in ((O_RLEG_F, 4, 20), (O_LLEG_F, 8, 20), (O_BODY_F, 4, 8),
                        (O_RARM_F, 0, 8), (O_LARM_F, 12, 8), (O_HAT_F, 4, 0)):
        _paste(v, im, reg, dx, dy)
    return v


def back_view(im):
    v = Image.new('RGBA', (16, ROWS), (0, 0, 0, 0))
    _paste(v, im, HEAD_B, 4, 0)
    _paste(v, im, BODY_B, 4, 8)
    _paste(v, im, LARM_B, 0, 8)
    _paste(v, im, RARM_B, 12, 8)
    _paste(v, im, LLEG_B, 4, 20)
    _paste(v, im, RLEG_B, 8, 20)
    for reg, dx, dy in ((O_LLEG_B, 4, 20), (O_RLEG_B, 8, 20), (O_BODY_B, 4, 8),
                        (O_LARM_B, 0, 8), (O_RARM_B, 12, 8), (O_HAT_B, 4, 0)):
        _paste(v, im, reg, dx, dy)
    return v


def side_view(im):
    v = Image.new('RGBA', (8, ROWS), (0, 0, 0, 0))
    _paste(v, im, HEAD_R, 0, 0)
    _paste(v, im, BODY_R, 2, 8)
    _paste(v, im, RARM_R, 2, 8)
    _paste(v, im, RLEG_R, 2, 20)
    for reg, dx, dy in ((O_RLEG_R, 2, 20), (O_BODY_R, 2, 8), (O_RARM_R, 2, 8), (O_HAT_R, 0, 0)):
        _paste(v, im, reg, dx, dy)
    return v


def sheet(im, scale=12, path='preview.png'):
    views = [front_view(im), back_view(im), side_view(im)]
    gap = 3
    W = sum(v.width for v in views) + gap * (len(views) + 1)
    H = ROWS + gap * 2
    canvas = Image.new('RGBA', (W, H), (26, 28, 34, 255))
    x = gap
    for v in views:
        canvas.alpha_composite(v, (x, gap))
        x += v.width + gap
    canvas = canvas.resize((W * scale, H * scale), Image.NEAREST)
    canvas.save(path)
    return canvas


def raw_grid(im, scale=8, path='grid.png'):
    big = Image.new('RGBA', (64, 64), (26, 28, 34, 255))
    big.alpha_composite(im)
    bg = Image.new('RGBA', (64, 64), (26, 28, 34, 255))
    for y in range(0, 64, 4):
        for x in range(0, 64, 4):
            if (x // 4 + y // 4) % 2 == 0:
                bg.paste((44, 47, 56, 255), (x, y, x + 4, y + 4))
    bg.alpha_composite(im)
    bg.resize((64 * scale, 64 * scale), Image.NEAREST).save(path)
    return bg


if __name__ == '__main__':
    import sys
    src = Image.open(sys.argv[1]).convert('RGBA')
    out = sys.argv[2] if len(sys.argv) > 2 else 'preview.png'
    sheet(src, path=out)
    print('saved', out)
