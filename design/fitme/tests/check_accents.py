"""V5: reuse provided imagery, preserve copy, screen 5, dimensions and footer slot."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import base64
import json

root=Path(__file__).resolve().parents[1]
scenes=json.loads((root/'scenes.json').read_text())
palette={'#D4E7EE','#CEBAE1','#FBE385'}
expected_images={2:2,4:1,5:0,6:3}

def texts(xml):
    return {n.attrib['id']:' '.join(' '.join(n.itertext()).split())
            for n in xml.iter() if n.tag.endswith('}text')}

with ZipFile(root/'FitMe-Figma-v4.zip') as previous:
    for s in scenes:
        number=s['number']
        old=ET.fromstring(previous.read(f'FitMe/screens/0{number}.svg'))
        new=ET.parse(root/'screens'/f'0{number}.svg').getroot()
        assert texts(old)==texts(new),f'Copy changed on screen {number}'
        assert new.attrib['viewBox']=='0 0 1440 1024'
        if number==5:
            assert ET.tostring(old)==ET.tostring(new),'Approved screen 5 changed'
            assert previous.read('FitMe/screens/05.png')==(root/'screens/05.png').read_bytes()
        images=[n for n in s['children'] if n['type']=='image']
        assert len(images)==expected_images[number]
        for image in images:
            assert base64.b64decode(image['data'])==(root/'assets'/image['asset']).read_bytes()
            assert image['asset'] in {'shoe.png','dumbbell.png','clock.png','heart.png','phone.png'}
            assert image['y']+image['h']<=928
        assert not any(n['name'].startswith('Accent /') for n in s['children']), 'Old underline marks remain'
        if number!=5:
            surrounds=[n for n in s['children'] if 'surround' in n['name']]
            assert len(surrounds)==3
            assert {n['stroke'] for n in surrounds}==palette
            assert all(n['fill']=='#FFFFFF' and n['strokeWidth']==6 for n in surrounds)
        if number==6:
            slot=next(n for n in s['children'] if n.get('role')=='footer-placeholder')
            assert (slot['x'],slot['y'],slot['w'],slot['h'])==(0,839,1440,185)
            assert slot['children']==[]
            assert all(n['y']+n['h']<=743 for n in s['children'] if n is not slot)

print('PASS: supplied image crops embedded without external requests; original copy retained;')
print('tariff palette used for simple outlines; screen 5 identical; 1440x1024 and empty 185 px slot intact.')
