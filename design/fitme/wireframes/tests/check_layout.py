"""All six wireframes, v5 copy/geometry, neutral fills and blank footer."""
from pathlib import Path
import json
import re
import struct
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
scenes=json.loads((ROOT/'scenes.json').read_text())
source={s['number']:s for s in json.loads((ROOT.parent/'scenes.json').read_text())}
assert [s['number'] for s in scenes]==[1,2,3,4,5,6]


def check_tree(nodes,w,h):
    for n in nodes:
        assert n['type'] in {'text','rect','frame','svg'},n['name']
        assert 0<=n['x'] and 0<=n['y'] and n['x']+n['w']<=w and n['y']+n['h']<=h,n['name']
        for key in ('fill','stroke','color'):
            c=n.get(key)
            if c:assert c[1:3].lower()==c[3:5].lower()==c[5:7].lower(),(n['name'],c)
        if n['type']=='svg':
            x=ET.fromstring(n['svg'])
            assert not any(t.tag.endswith(('text','image')) for t in x.iter())
        if n['type']=='frame':check_tree(n['children'],n['w'],n['h'])
        if n['type']=='text':assert n['line']>=n['size'] and n['text']


def compare(old,new):
    assert (old['x'],old['y'],old['w'],old['h'])==(new['x'],new['y'],new['w'],new['h']),old['name']
    assert old['name']==new['name']
    if old['type']=='text':
        for k in ('text','size','weight','align','line'):assert old[k]==new[k],(old['name'],k)
        assert new['type']=='text'
    elif old['type'] in {'svg','image'}:
        assert new['role']=='image-placeholder'
    elif old['type']=='frame':
        assert len(old['children'])==len(new['children'])
        for a,b in zip(old['children'],new['children']):compare(a,b)


for s in scenes:
    assert (s['w'],s['h'])==(1440,1024)
    check_tree(s['children'],1440,1024)
    name=f'0{s["number"]}'
    svg=(ROOT/'screens'/f'{name}.svg').read_text()
    tree=ET.fromstring(svg)
    assert tree.attrib['viewBox']=='0 0 1440 1024'
    assert not any(n.tag.endswith('image') for n in tree.iter()),'No finished artwork in wireframes'
    assert '<text ' in svg,'SVG must contain text, not outlined words'
    assert not re.search(r'(?:href|src)=["\']https?://',svg)
    png=(ROOT/'screens'/f'{name}.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II',png[16:24])==(1440,1024)
    if s['number'] in source:
        old=source[s['number']]
        assert len(old['children'])==len(s['children'])
        for a,b in zip(old['children'],s['children']):compare(a,b)

six=scenes[-1]
slot=next(n for n in six['children'] if n.get('role')=='footer-placeholder')
assert (slot['x'],slot['y'],slot['w'],slot['h'])==(0,839,1440,185)
assert slot['children']==[] and slot['fill']=='#FFFFFF' and not slot.get('stroke')
assert all(n['y']+n['h']<=743 for n in six['children'] if n is not slot)
three=scenes[2]
assert [n['x'] for n in three['children'] if n['type']=='frame']==[100,520,940]
assert sum(n['name']=='Buy label' for c in three['children'] for n in c.get('children',[]))==3
# Retain only the real hero/tariff controls, not invented category or information buttons.
for s in scenes:
    if s['number'] in (2,4,5,6):
        assert 'button' not in json.dumps(s).lower()
manifest=json.loads((ROOT/'plugin/manifest.json').read_text())
assert manifest['networkAccess']['allowedDomains']==['none']
print('PASS: six 1440x1024 monochrome wireframes; 2/4/5/6 retain v5 copy and geometry;')
print('image placeholders replace artwork, real controls retained, footer slot exactly 185 px and empty.')
