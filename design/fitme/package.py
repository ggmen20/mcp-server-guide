"""Package the finished SVG/PNG/plugin deliverables; stdlib only."""
from pathlib import Path
import shutil
import struct
from zipfile import ZipFile, ZIP_DEFLATED
import json

root=Path(__file__).resolve().parent
scenes=json.loads((root/'scenes.json').read_text())
for s in scenes:
    png=(root/'screens'/f'0{s["number"]}.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II',png[16:24])==(s['w'],s['h']), 'Re-render PNG previews first'
files=['README.md','index.html','plugin/manifest.json','plugin/code.js','fonts/KantumruyPro.ttf','fonts/OFL.txt']
files += [str(p.relative_to(root)) for p in sorted((root/'assets').iterdir()) if p.is_file()]
files += [f'screens/0{s["number"]}.{ext}' for s in scenes for ext in ['svg','png']]
archive=root/'FitMe-Figma-v5.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
    for name in files:z.write(root/name,'FitMe/'+name)
with ZipFile(archive) as z:
    assert z.testzip() is None
    for name in files:assert z.read('FitMe/'+name)==(root/name).read_bytes()
# Preserve the user's previously working download URL as an alias of v5.
shutil.copyfile(archive,root/'FitMe-Figma.zip')
print(f'Packaged {len(files)} files: {archive.name}, {archive.stat().st_size} bytes')
