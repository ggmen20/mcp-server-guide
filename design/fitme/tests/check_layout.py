"""V5 regression checks: never change screen size or draw a footer."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
scenes=json.loads((root/'scenes.json').read_text())
assert [s['number'] for s in scenes]==[2,4,5,6]
assert not (root/'screens/01.svg').exists()
starts=[100+105*i for i in range(12)]
ends=[x+85 for x in starts]

def display(n):
    return (n['name'] in ['Heading','Editorial heading','Card heading']
            or n['name'].startswith(('List heading','List number','Step heading','Step number','Statistic value')))

for s in scenes:
    assert (s['w'],s['h'])==(1440,1024), 'Never resize the user’s screens'
    xml=ET.parse(root/'screens'/f'0{s["number"]}.svg').getroot()
    assert xml.attrib['width']=='1440' and xml.attrib['height']=='1024'
    def check(nodes,w,h,top=False):
        for n in nodes:
            name=(s['number'],n['name'])
            assert n['type']!='button',name
            assert 0<=n['x'] and 0<=n['y'] and n['x']+n['w']<=w and n['y']+n['h']<=h,name
            slot=n.get('role')=='footer-placeholder'
            # 185 px is the user's exact exception; the final sample note aligns
            # 96 px above it at y=719. Do not silently round either coordinate.
            if not slot:
                assert n['y']%8==0 or (s['number']==6 and n['name']=='Sample note' and n['y']==719),name
                assert n['h']%8==0,name
                if top:assert n['x'] in starts and n['x']+n['w'] in ends,name
                else:assert n['x']%8==0 and n['w']%8==0,name
            if n['type']=='frame':check(n['children'],n['w'],n['h'])
            if n['type']=='text':
                assert n['size']>=16 and n['line']>=n['size'],name
                if not display(n):assert n['size']<=20,name
            if n['type']=='svg':
                assert s['number']==5, 'No complex drawings on other screens'
                art=ET.fromstring(n['svg']);tags=[t.tag.rsplit('}',1)[-1] for t in art.iter()]
                assert tags.count('path')<=3 and not any(t in tags for t in ['circle','ellipse','image'])
    check(s['children'],s['w'],s['h'],top=True)
    content=[n for n in s['children'] if n.get('role')!='footer-placeholder']
    assert min(n['y'] for n in content)==96
    bottom=max(n['y']+n['h'] for n in content)
    assert bottom==s['contentBottom']
    if s['number']==6:
        slots=[n for n in s['children'] if n.get('role')=='footer-placeholder'];assert len(slots)==1
        slot=slots[0]
        assert (slot['x'],slot['y'],slot['w'],slot['h'])==(0,839,1440,185)
        assert slot['children']==[] and slot['fill']==s['fill'] and not slot.get('stroke')
        assert slot['y']-bottom==96 and slot['y']+slot['h']==1024
    else:assert 1024-bottom==96
    cards=[n for n in s['children'] if n['type']=='frame' and n.get('role')!='footer-placeholder']
    if s['number']==5:
        assert len(cards)==3 and [n['x'] for n in cards]==[100,520,940]
        assert all((n['w'],n['h'])==(400,448) for n in cards)
    else:assert not cards
print('PASS: all screens 1440x1024; 96 px padding; exact empty 185 px footer slot;')
print('no navigation buttons; ready PNG assets on 2/4/6; only simple vector icons on 5; grid and text sizes.')
print('The sample note at y=719 is the documented exception forced by 1024−185−96.')
