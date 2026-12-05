"""Verify v4 adds only flat accent marks, preserving the approved v3 SVGs."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
expected={2:4,4:3,5:0,6:3}
with ZipFile(root/'FitMe-Figma-v3.zip') as baseline:
    for number,count in expected.items():
        old=ET.fromstring(baseline.read(f'FitMe/screens/0{number}.svg'))
        new=ET.parse(root/'screens'/f'0{number}.svg').getroot()
        accents=[c for c in new if c.attrib.get('id','').startswith('Accent /')]
        assert len(accents)==count,(number,len(accents))
        for group in accents:
            assert len(group)==1
            shape=group[0]
            assert shape.tag.endswith('rect')
            assert shape.attrib['fill'] in ['#F5DB72','#C6B8DA']
            assert float(shape.attrib['y'])+float(shape.attrib['height'])<=839
            new.remove(group)
        # Geometry, typography, icons, copy, background, slot and stacking order
        # of all previously approved objects must remain exactly identical.
        assert ET.tostring(old)==ET.tostring(new),f'Existing objects changed on screen {number}'
print('PASS: only 10 flat yellow/lavender accent marks added on 2/4/6;')
print('all previous SVG objects are identical to v3; screen 5 and footer slot unchanged.')
