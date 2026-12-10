"""Six monochrome wireframes derived FROM FitMe's final design, never vice versa.
1/3 are reconstructed from user screenshots; 2/4/5/6 preserve v5 scene geometry.
No network access and no writes outside this directory.
"""
from pathlib import Path
from copy import deepcopy
from html import escape
import json
import sys

ROOT = Path(__file__).resolve().parent
DESIGN = ROOT.parent
sys.path.insert(0, str(DESIGN))
from build import text, rect, svg_node

INK = '#202020'
MUTED = '#555555'
LINE = '#929292'
WHITE = '#FFFFFF'


def frame(name, x, y, w, h, children, fill=WHITE, radius=0, stroke=None, **extra):
    return dict(type='frame', name=name, x=x, y=y, w=w, h=h, children=children,
                fill=fill, radius=radius, stroke=stroke, **extra)


def placeholder(name, x, y, w, h, label):
    """An editable image slot, not a grayscale raster of the finished artwork."""
    size = 16 if w < 250 or h < 100 else 20
    label_width = min(w-16, max(64, len(label)*size*.55+24))
    label_height = min(h-8, 32)
    label_y = (h-label_height)/2
    cross = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
             f'viewBox="0 0 {w} {h}"><path d="M 0 0 L {w} {h} M {w} 0 L 0 {h}" '
             f'fill="none" stroke="#BDBDBD" stroke-width="1"/></svg>')
    return frame(name,x,y,w,h,[
        dict(type='svg',name='Image placeholder / diagonals',x=0,y=0,w=w,h=h,svg=cross),
        rect('Image placeholder / label background',(w-label_width)/2,label_y,label_width,label_height,'#F2F2F2'),
        text('Image placeholder / label',(w-label_width)/2,label_y,label_width,label,size,400,MUTED,'CENTER',label_height),
    ],fill='#F2F2F2',stroke=LINE,role='image-placeholder')


def scene(number, title, children, source):
    return dict(number=number,name=f'0{number} / WIREFRAME / {title}',w=1440,h=1024,
                fill=WHITE,source=source,children=children)


def hero():
    # Measured against the supplied 2880x2048 screenshot at 50%.
    logo=placeholder('Brand image',100,13,85,85,'Logo')
    logo['fill']=WHITE
    logo['stroke']=None
    logo['children'][0]['svg']='<svg xmlns="http://www.w3.org/2000/svg" width="85" height="85" viewBox="0 0 85 85"><circle cx="42.5" cy="42.5" r="42" fill="#F2F2F2" stroke="#929292"/><path d="M 13 13 L 72 72 M 72 13 L 13 72" stroke="#BDBDBD" fill="none"/></svg>'
    n = [logo,
         text('Brand name',193,38,140,'FitMe',24,500,INK,line=32),
         rect('Register button',1045,35,190,46,WHITE,stroke=INK),
         text('Register label',1045,42,190,'Register',24,500,INK,'CENTER',32),
         rect('Language control',1255,35,85,46,WHITE,stroke=INK),
         text('Language label',1263,47,36,'ENG',12,500,INK,line=24),
         dict(type='svg',name='Language globe',x=1305,y=45,w=25,h=25,
              svg='<svg xmlns="http://www.w3.org/2000/svg" width="25" height="25" viewBox="0 0 25 25"><g fill="none" stroke="#202020"><circle cx="12.5" cy="12.5" r="12"/><ellipse cx="12.5" cy="12.5" rx="6" ry="12"/><path d="M .5 12.5 H 24.5 M 12.5 .5 V 24.5 M 3 5.5 Q 12.5 11 22 5.5 M 3 19.5 Q 12.5 14 22 19.5"/></g></svg>'),
         text('Hero heading',100,136,1240,'FitMe: workouts that are right for you',64,700,INK,'CENTER',80),
         placeholder('Left illustration collage',100,224,420,800,'Illustrations'),
         placeholder('Right illustration collage',940,240,400,784,'Illustrations'),
         rect('Download button',625,264,190,40,WHITE,20,INK),
         text('Download label',625,272,190,'DOWNLOAD',16,500,INK,'CENTER',24),
         placeholder('Central app screenshot',528,322,388,702,'App screen')]
    return scene(1,'HERO',n,'User screenshot image-5.png; measured reconstruction, not API layer geometry')


def tariffs():
    n = [text('Heading',310,96,820,'TARIFF SELECTION',64,700,INK,'CENTER',80)]
    features = [
        ('unlimited access tothe club',330,32),
        ('gym',370,32),
        ('inBody body composition\nanalysis',410,56),
        ('free workouts with trainer\n(Smart Start)',474,56),
        ('mobile app',538,32),
        ('group classes',578,32),
        ('SPA area',618,32),
        ('access to all clubs in the chain',658,32),
        ('access for friends',698,32),
        ('family access',738,32),
    ]
    for i,(title,price) in enumerate([('Light','1700'),('Smart','2400'),('Infinity','2800')]):
        x=100+420*i
        c=[text('Tariff name',0,26,400,title,48,500,INK,'CENTER',64)]
        for j,(copy,y,_) in enumerate(features):
            included = j < (5 if i==0 else 6 if i==1 else 10)
            path = 'M 3 13 L 8 18 L 17 3' if included else 'M 4 4 L 16 16 M 16 4 L 4 16'
            symbol=f'<svg xmlns="http://www.w3.org/2000/svg" width="20" height="24" viewBox="0 0 20 24"><path d="{path}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            c += [dict(type='svg',name=f'Feature {j+1} / '+('included' if included else 'excluded'),
                       x=24,y=y-214+4,w=20,h=24,svg=symbol),
                  text(f'Feature {j+1}',56,y-214,336,copy,20,500,INK,line=24)]
        ruble='<svg xmlns="http://www.w3.org/2000/svg" width="16" height="20" viewBox="0 0 16 20"><path d="M 4 19 V 2 H 9 C 16 2 16 11 9 11 H 1 M 1 15 H 11" fill="none" stroke="#202020" stroke-width="1.8"/></svg>'
        c += [frame('Monthly price / '+price+' RUB',24,590,352,32,[
                  text('Price amount',90,0,48,price,20,500,INK,line=32),
                  dict(type='svg',name='Ruble currency symbol',x=142,y=7,w=16,h=20,svg=ruble),
                  text('Price period',162,0,100,'per month',20,500,INK,line=32)]),
              rect('Buy button',105,634,190,52,WHITE,26,INK),
              text('Buy label',105,640,190,'Buy',32,500,INK,'CENTER',40)]
        card=frame('Tariff / '+title,x,214,400,714,c,radius=40,stroke=LINE)
        card['strokeWidth']=2
        n.append(card)
    return scene(3,'TARIFF SELECTION',n,'User screenshot image-4.png; measured reconstruction, not API layer geometry')


def simplify(node):
    n=deepcopy(node)
    if n['type']=='image':
        label={'shoe.png':'Shoe','dumbbell.png':'Dumbbell','clock.png':'Clock','heart.png':'Heart','phone.png':'App screen'}[n['asset']]
        return placeholder(n['name'],n['x'],n['y'],n['w'],n['h'],label)
    if n['type']=='svg':
        return placeholder(n['name'],n['x'],n['y'],n['w'],n['h'],'Illustration')
    if n['type']=='text':
        n['color']=MUTED if n['color']=='#4A5342' else INK
    else:
        n['fill']=WHITE
        if n.get('stroke'):
            n['stroke']=LINE
            n['strokeWidth']=1
        elif n['name']=='Step badge':
            n['stroke']=LINE
        if n['type']=='frame':
            n['children']=[simplify(c) for c in n['children']]
    return n


def build():
    source=json.loads((DESIGN/'scenes.json').read_text())
    scenes=[hero(),tariffs()]
    for s in source:
        scenes.append(scene(s['number'],s['name'].split(' / ',1)[1],
                            [simplify(n) for n in s['children']],
                            'FitMe v5 scenes.json; node positions, dimensions and copy retained'))
    scenes.sort(key=lambda s:s['number'])
    (ROOT/'screens').mkdir(parents=True,exist_ok=True)
    for s in scenes:
        svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1024" '
             f'viewBox="0 0 1440 1024" role="img" aria-label="{escape(s["name"])}">'
             f'<title>{escape(s["name"])}</title><rect width="1440" height="1024" fill="{WHITE}"/>'
             + ''.join(svg_node(n) for n in s['children'])+'</svg>')
        (ROOT/'screens'/f'0{s["number"]}.svg').write_text(svg)
    (ROOT/'scenes.json').write_text(json.dumps(scenes,ensure_ascii=False,indent=2))
    (ROOT/'plugin').mkdir(exist_ok=True)
    template=(ROOT/'plugin/template.js').read_text()
    (ROOT/'plugin/code.js').write_text(template.replace('/*__SCENES__*/[]',json.dumps(scenes,ensure_ascii=False)))
    print('Built six separate 1440x1024 wireframes. Finished design files are untouched.')


if __name__=='__main__':
    build()
