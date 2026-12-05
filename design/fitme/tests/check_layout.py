"""Revision 2: grid, spacing, no navigation buttons, non-card sections, footer."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
scenes=json.loads((root/'scenes.json').read_text())
assert [s['number'] for s in scenes]==[2,4,5,6]
assert not (root/'screens/01.svg').exists(), 'Screen 1 must not be regenerated'
WIDTH,MARGIN,GUTTER,COUNT=1440,100,20,12
COLUMN=(WIDTH-2*MARGIN-(COUNT-1)*GUTTER)/COUNT
assert COLUMN==85
starts=[MARGIN+(COLUMN+GUTTER)*i for i in range(COUNT)]
ends=[x+COLUMN for x in starts]

def span(count):return COLUMN*count+GUTTER*(count-1)

def display(n):
    return (n['name'] in ['Heading','Editorial heading','Card heading','Chart heading','Footer brand',
                         'Completed sessions value','Weekly activity value']
            or n['name'].startswith(('List heading','List number','Step heading','Step number')))

for scene in scenes:
    assert scene['w']==WIDTH
    ET.parse(root/'screens'/f'0{scene["number"]}.svg')
    def check(nodes,pw,ph,top=False):
        for n in nodes:
            name=(scene['number'],n['name'])
            assert n['type']!='button',name
            assert n['x']>=0 and n['y']>=0,name
            assert n['x']+n['w']<=pw and n['y']+n['h']<=ph,name
            assert n['y']%8==0,name
            # 1 px visual rules are strokes, not spacing blocks.
            assert n['h']%8==0 or (n['type']=='rect' and n['h']==1),name
            footer=n.get('role')=='footer'
            if footer:
                assert n['x']==0 and n['w']==WIDTH,name
            elif top:
                assert n['x'] in starts and n['x']+n['w'] in ends,name
            else:
                assert n['x']%8==0 and n['w']%8==0,name
            if n['type']=='frame':check(n['children'],n['w'],n['h'],top=footer)
            if n['type']=='text':
                assert n['size']>=16,name
                assert n['line']>=n['size'] and n['line']%8==0,name
                if not display(n):assert 16<=n['size']<=20,name
    check(scene['children'],scene['w'],scene['h'],top=True)
    content=[n for n in scene['children'] if n.get('role')!='footer']
    assert min(n['y'] for n in content)==96
    bottom=max(n['y']+n['h'] for n in content)
    assert bottom==scene['contentBottom']
    if scene['number']==6:
        footer=next(n for n in scene['children'] if n.get('role')=='footer')
        assert footer['y']-bottom==96
        assert footer['y']+footer['h']==scene['h']
        assert footer['children'], 'Footer must contain brand and links'
    else:assert scene['h']-bottom==96
    heading=next(n for n in scene['children'] if n['name']=='Heading')
    assert heading['x']==310 and heading['w']==span(8)==820
    frames=[n for n in scene['children'] if n['type']=='frame' and n.get('role')!='footer']
    if scene['number']==5:
        assert len(frames)==3
        assert [n['x'] for n in frames]==[100,520,940]
        assert all(n['w']==span(4)==400 for n in frames)
        assert all(n['y']==304 and n['h']==448 for n in frames)
    else:assert not frames, 'Sections 2, 4 and 6 must not use cards'

print('PASS: 4 revised screens; 1440 px; 12 x 85 columns; 20 px gutter; 100 px margins;')
print('8-column headings; 16–20 px body; 96 px top/bottom section padding; 8 px spacing;')
print('no navigation buttons; only screen 5 uses cards; screen 6 has a full-width footer;')
print('valid SVG; all boxes within bounds; screen 1 is not generated.')
print('Source tariffs and original footer require the runtime audit inside Figma.')
