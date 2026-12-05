"""Validate new screens against the user's complete layout requirements.

Horizontal grid geometry (85 px columns, 20 px gutters, 100 px margins)
takes precedence over the 8 px internal/vertical spacing scale.
"""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
scenes = json.loads((root / 'scenes.json').read_text())
assert [s['number'] for s in scenes] == [2, 4, 5]
WIDTH, MARGIN, GUTTER, COUNT = 1440, 100, 20, 12
COLUMN = (WIDTH - 2 * MARGIN - (COUNT - 1) * GUTTER) / COUNT
assert COLUMN == 85
starts = [MARGIN + (COLUMN + GUTTER) * i for i in range(COUNT)]
ends = [x + COLUMN for x in starts]

def span(count):
    return COLUMN * count + GUTTER * (count - 1)

for scene in scenes:
    assert (scene['w'], scene['h']) == (WIDTH, 1024)
    ET.parse(root / 'screens' / f'0{scene["number"]}.svg')

    def check(nodes, pw, ph, top=False):
        for node in nodes:
            name = (scene['number'], node['name'])
            assert node['x'] >= 0 and node['y'] >= 0, name
            assert node['x'] + node['w'] <= pw, name
            assert node['y'] + node['h'] <= ph, name
            assert node['y'] % 8 == 0 and node['h'] % 8 == 0, name
            if top:
                # Every top-level layout box must span whole columns — not
                # just the cards. This catches misaligned buttons/signatures.
                assert node['x'] in starts, name
                assert node['x'] + node['w'] in ends, name
            else:
                assert node['x'] % 8 == 0 and node['w'] % 8 == 0, name
            if node['type'] == 'frame':
                check(node['children'], node['w'], node['h'])
            if node['type'] == 'text':
                assert node['size'] >= 16, name
                assert node['line'] >= node['size'] and node['line'] % 8 == 0, name
                if node['name'] not in ('Heading', 'Card heading', 'Signature'):
                    assert 16 <= node['size'] <= 20, name

    check(scene['children'], scene['w'], scene['h'], top=True)
    cards = [n for n in scene['children'] if n['type'] == 'frame']
    assert [n['x'] for n in cards] == [100, 520, 940]
    assert all(n['w'] == span(4) == 400 for n in cards)
    assert all(n['y'] == 304 and n['h'] == 448 for n in cards)
    assert cards[1]['x'] - cards[0]['x'] - cards[0]['w'] == GUTTER
    assert cards[-1]['x'] + cards[-1]['w'] == WIDTH - MARGIN
    heading = next(n for n in scene['children'] if n['name'] == 'Heading')
    assert heading['x'] == 310 and heading['w'] == span(8) == 820
    assert heading['x'] + heading['w'] / 2 == WIDTH / 2
    buttons = [n for n in scene['children'] if n['type'] == 'button']
    assert [n['x'] for n in buttons] == [310, 940]
    assert all(n['w'] == span(2) == 190 and n['h'] == 48 for n in buttons)
    for card in cards:
        title = next(n for n in card['children'] if n['name'] == 'Card heading')
        desc = next(n for n in card['children'] if n['name'] == 'Description')
        art = next(n for n in card['children'] if n['type'] == 'svg')
        assert art['x'] == title['x'] == desc['x'] == 24
        assert title['w'] == desc['w'] == card['w'] - 2 * 24
        assert desc['y'] - title['y'] - title['h'] == 16

print('PASS: screens 2, 4, 5 match all supplied numerical requirements:')
print('1440 px; 12 x 85 px columns; 20 px gutter; 100 px margins;')
print('8-column headings; 4-column cards; 2-column buttons; 16–20 px body;')
print('8 px vertical/internal spacing; bounds; valid SVG XML.')
print('Original screen 1 dimensions were read from Figma as 1440 x 1024;')
print('this test does not certify the rest of source screens 1, 3 or 6.')
