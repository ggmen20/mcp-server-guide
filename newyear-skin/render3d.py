"""Oblique ("2.5D") preview renderer for a 64x64 Minecraft skin.

Every body part is drawn as a box: front face straight on, right side and top
faces sheared to the upper right (0.5 px per texture pixel). The second layer
(beanie, jacket, sleeves, trousers) is drawn as a box 1 pixel bigger than the
part it covers, exactly like Minecraft does.
"""
from PIL import Image

HEAD = dict(size=(8, 8, 8), front=(8, 8, 8, 8), right=(0, 8, 8, 8), top=(8, 0, 8, 8))
BODY = dict(size=(8, 12, 4), front=(20, 20, 8, 12), right=(16, 20, 4, 12), top=(20, 16, 8, 4))
RARM = dict(size=(4, 12, 4), front=(44, 20, 4, 12), right=(40, 20, 4, 12), top=(44, 16, 4, 4))
LARM = dict(size=(4, 12, 4), front=(36, 52, 4, 12), right=(40, 52, 4, 12), top=(36, 48, 4, 4))
RLEG = dict(size=(4, 12, 4), front=(4, 20, 4, 12), right=(0, 20, 4, 12), top=(4, 16, 4, 4))
LLEG = dict(size=(4, 12, 4), front=(20, 52, 4, 12), right=(24, 52, 4, 12), top=(20, 48, 4, 4))

O_HEAD = dict(size=(8, 8, 8), front=(40, 8, 8, 8), right=(32, 8, 8, 8), top=(40, 0, 8, 8))
O_BODY = dict(size=(8, 12, 4), front=(20, 36, 8, 12), right=(16, 36, 4, 12), top=(20, 32, 8, 4))
O_RARM = dict(size=(4, 12, 4), front=(44, 36, 4, 12), right=(40, 36, 4, 12), top=(44, 32, 4, 4))
O_LARM = dict(size=(4, 12, 4), front=(52, 52, 4, 12), right=(56, 52, 4, 12), top=(52, 48, 4, 4))
O_RLEG = dict(size=(4, 12, 4), front=(4, 36, 4, 12), right=(0, 36, 4, 12), top=(4, 32, 4, 4))
O_LLEG = dict(size=(4, 12, 4), front=(4, 52, 4, 12), right=(0, 52, 4, 12), top=(4, 48, 4, 4))

S = 4          # supersampling: one texture pixel = S x S screen pixels
K = 0.5        # depth foreshortening per texture pixel


def _crop(im, r):
    return im.crop((r[0], r[1], r[0] + r[2], r[1] + r[3]))


def draw_box(canvas, im, part, x, y, inflate=0):
    """(x, y) is the top-left corner of the front face, in texture pixels."""
    w, h, d = part['size']
    w += inflate
    h += inflate
    d += inflate
    X = int(x * S - inflate * S / 2)
    Y = int(y * S - inflate * S / 2)
    f = K * S

    side = _crop(im, part['right'])
    top = _crop(im, part['top'])
    front = _crop(im, part['front'])

    # right side face: one column per depth slice, shifted up-right
    for j in range(d):
        src = min(side.width - 1, j)
        col = side.crop((src, 0, src + 1, side.height)).resize((int(f), h * S), Image.NEAREST)
        canvas.alpha_composite(col, (int(X + w * S + j * f), int(Y - j * f)))

    # top face: one row per depth slice, shifted up-right
    for j in range(d):
        src = max(0, top.height - 1 - j)
        row = top.crop((0, src, top.width, src + 1)).resize((w * S, int(f)), Image.NEAREST)
        canvas.alpha_composite(row, (int(X + j * f), int(Y - (j + 1) * f)))

    canvas.alpha_composite(front.resize((w * S, h * S), Image.NEAREST), (X, Y))


def render(im, scale=8):
    W, H = 34 * S, 46 * S
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ox, oy = 6, 10
    draw_box(canvas, im, RLEG, ox + 6, oy + 20)
    draw_box(canvas, im, LLEG, ox + 8, oy + 20)
    draw_box(canvas, im, BODY, ox + 4, oy + 8)
    draw_box(canvas, im, RARM, ox + 0, oy + 8)
    draw_box(canvas, im, LARM, ox + 12, oy + 8)
    draw_box(canvas, im, O_RLEG, ox + 6, oy + 20, inflate=1)
    draw_box(canvas, im, O_LLEG, ox + 8, oy + 20, inflate=1)
    draw_box(canvas, im, O_BODY, ox + 4, oy + 8, inflate=1)
    draw_box(canvas, im, O_RARM, ox + 0, oy + 8, inflate=1)
    draw_box(canvas, im, O_LARM, ox + 12, oy + 8, inflate=1)
    draw_box(canvas, im, HEAD, ox + 4, oy)
    draw_box(canvas, im, O_HEAD, ox + 4, oy, inflate=1)
    canvas = canvas.resize((W // 2, H // 2), Image.NEAREST)   # 2x per texture pixel
    return canvas.resize((W // 2 * scale, H // 2 * scale), Image.NEAREST)


def collage(images, path, scale=8, pad=8, bg=(26, 28, 34, 255)):
    tiles = [render(im, scale) for im in images]
    W = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    H = max(t.height for t in tiles) + pad * 2
    canvas = Image.new('RGBA', (W, H), bg)
    x = pad
    for t in tiles:
        canvas.alpha_composite(t, (x, pad))
        x += t.width + pad
    canvas.save(path)
    return canvas


def _trim(tile):
    box = tile.getbbox()
    return tile.crop(box) if box else tile


def presentation(images, labels, path, scale=7, pad=18, bg=(24, 26, 32, 255),
                 fg=(226, 232, 240, 255), font_path='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
    from PIL import ImageDraw, ImageFont
    tiles = [_trim(render(im, scale)) for im in images]
    font = ImageFont.truetype(font_path, max(14, scale * 3))
    label_h = max(14, scale * 3) + 10
    W = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    H = max(t.height for t in tiles) + label_h + pad * 2
    canvas = Image.new('RGBA', (W, H), bg)
    draw = ImageDraw.Draw(canvas)
    x = pad
    for t, label in zip(tiles, labels):
        canvas.alpha_composite(t, (x, pad + (max(tt.height for tt in tiles) - t.height)))
        tw = draw.textlength(label, font=font)
        draw.text((x + (t.width - tw) / 2, H - pad - label_h + 6), label, font=font, fill=fg)
        x += t.width + pad
    canvas.save(path)
    return canvas
