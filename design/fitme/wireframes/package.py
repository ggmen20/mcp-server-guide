"""Package only the six wireframes, not the finished color designs."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import struct

ROOT=Path(__file__).resolve().parent
files=['README.md','index.html','scenes.json','plugin/manifest.json','plugin/code.js',
       'fonts/KantumruyPro.ttf','fonts/OFL.txt']
for number in range(1,7):
    stem=f'screens/0{number}'
    png=(ROOT/(stem+'.png')).read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',png[16:24])==(1440,1024)
    files.extend([stem+'.svg',stem+'.png'])
archive=ROOT/'FitMe-Wireframes-6.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
    for f in files:z.write(ROOT/f,'FitMe-Wireframes/'+f)
with ZipFile(archive) as z:
    assert z.testzip() is None
    for f in files:assert z.read('FitMe-Wireframes/'+f)==(ROOT/f).read_bytes()
print(f'Packaged {len(files)} files: {archive.name}, {archive.stat().st_size} bytes')
