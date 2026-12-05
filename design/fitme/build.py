"""Build the Figma import package and standalone vector previews (no dependencies)."""
from pathlib import Path
import json
from html import escape

ROOT = Path(__file__).resolve().parent
BG = '#D0DFB8'
INK = '#171A14'
MUTED = '#4A5342'
YELLOW = '#F5DB72'
PURPLE = '#C6B8DA'


def art(content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="352" height="208" viewBox="0 0 352 208"><g stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{content}</g></svg>'''


ART = {
    'target': art('''<ellipse cx="176" cy="108" rx="100" ry="84" fill="#EAF0DF" stroke="none"/>
<path d="M60 50l8-14m-17 5 20 4M286 160l8-14m-17 5 20 4" fill="none"/>
<circle cx="169" cy="108" r="65" fill="#F5DB72"/><circle cx="169" cy="108" r="44" fill="white"/><circle cx="169" cy="108" r="22" fill="#C6B8DA"/>
<path d="m169 108 70-66m-6 5 1-22 16-14 1 21 19 1-16 15-21-1" fill="#C6B8DA"/>
<path d="m83 169-12 13m184-105 17 1M123 29l-3-13" fill="none"/>
<circle cx="282" cy="117" r="6" fill="#C6B8DA" stroke="none"/>'''),
    'calendar': art('''<ellipse cx="177" cy="108" rx="101" ry="85" fill="#EAF0DF" stroke="none"/>
<g transform="rotate(-5 170 107)"><rect x="100" y="36" width="146" height="142" rx="16" fill="white"/><path d="M100 77h146"/><path d="M100 52q0-16 16-16h114q16 0 16 16v25H100Z" fill="#C6B8DA"/>
<path d="M131 26v23m85-23v23" stroke-width="6"/><path d="m123 101 5 5 9-11m25 8h11m27 0h11m-86 28h11m28 0h11m-50 24h11m28 0h11" fill="none"/>
<circle cx="215" cy="147" r="35" fill="#F5DB72"/><path d="M215 125v24l15 9" fill="none"/></g>
<path d="m67 79 10-3m-6-5 2 12m201 0 9-13m-4 105 13 5" fill="none"/>'''),
    'progress': art('''<ellipse cx="176" cy="107" rx="100" ry="84" fill="#EAF0DF" stroke="none"/>
<path d="M96 166V51m0 115h160" fill="none"/>
<rect x="117" y="121" width="30" height="45" rx="5" fill="#C6B8DA"/><rect x="163" y="93" width="30" height="73" rx="5" fill="#F5DB72"/><rect x="209" y="55" width="30" height="111" rx="5" fill="white"/>
<path d="m113 97 51-29 26 7 54-43m-21 0h21v21" fill="none" stroke-width="3"/>
<path d="m69 139 6-13m-13 4 18 4m190-17 7-13m-14 5 19 3" fill="none"/>
<circle cx="134" cy="49" r="5" fill="#F5DB72" stroke="none"/>'''),
    'goals': art('''<ellipse cx="176" cy="108" rx="102" ry="84" fill="#EAF0DF" stroke="none"/>
<g transform="rotate(-6 176 107)"><rect x="113" y="31" width="127" height="151" rx="16" fill="white"/>
<rect x="147" y="23" width="59" height="23" rx="8" fill="#C6B8DA"/>
<rect x="130" y="68" width="22" height="22" rx="6" fill="#F5DB72"/><rect x="130" y="105" width="22" height="22" rx="6" fill="#F5DB72"/><rect x="130" y="142" width="22" height="22" rx="6" fill="#EAF0DF"/>
<path d="m135 78 4 5 9-11m-13 43 4 5 9-11m17-32h45m-45 38h45m-45 38h30" fill="none"/></g>
<path d="m80 57 7-13m-15 5 19 4m176 93 10 4m-6-10 2 15" fill="none"/>
<circle cx="264" cy="68" r="12" fill="#C6B8DA"/>'''),
    'phone': art('''<ellipse cx="176" cy="108" rx="100" ry="84" fill="#EAF0DF" stroke="none"/>
<g transform="rotate(6 176 104)"><rect x="131" y="16" width="92" height="179" rx="19" fill="#171A14"/>
<rect x="138" y="24" width="78" height="161" rx="14" fill="white"/>
<rect x="156" y="25" width="42" height="10" rx="5" fill="#171A14"/>
<rect x="147" y="48" width="60" height="72" rx="9" fill="#C6B8DA"/>
<circle cx="177" cy="65" r="7" fill="#F5DB72"/><path d="m176 76-10 17 15 2 8 15m-15-30 17 7m-18 9-15 16" fill="none"/>
<path d="M149 132h40m-40 9h53" fill="none"/><rect x="148" y="153" width="59" height="17" rx="7" fill="#F5DB72"/>
<path d="M166 177h23"/></g>
<path d="m89 92 9-3m-6-6 2 14m157 37 9-3m-6-6 2 14" fill="none"/>
<circle cx="259" cy="54" r="8" fill="#F5DB72" stroke="none"/>'''),
    'trophy': art('''<ellipse cx="176" cy="108" rx="100" ry="84" fill="#EAF0DF" stroke="none"/>
<path d="M130 53h-24v26q0 31 37 33m79-59h24v26q0 31-37 33" fill="none" stroke-width="4"/>
<path d="M131 36h90v53q0 43-45 43t-45-43Z" fill="#F5DB72"/>
<path d="m176 57 7 14 16 3-12 12 3 16-14-8-15 8 3-16-12-12 17-3Z" fill="white"/>
<path d="M176 133v26" stroke-width="9"/><rect x="147" y="160" width="58" height="15" rx="5" fill="#C6B8DA"/><rect x="134" y="175" width="84" height="13" rx="5" fill="white"/>
<path d="m86 49 5-13m-13 4 18 5m163 85 6-13m-14 4 20 5M235 24l5-8" fill="none"/>
<circle cx="94" cy="149" r="7" fill="#C6B8DA" stroke="none"/>'''),
    'strength': art('''<ellipse cx="176" cy="108" rx="103" ry="84" fill="#EAF0DF" stroke="none"/>
<g transform="rotate(-24 176 108)"><rect x="105" y="97" width="143" height="22" rx="7" fill="white"/>
<rect x="99" y="63" width="28" height="90" rx="9" fill="#C6B8DA"/><rect x="80" y="79" width="22" height="58" rx="8" fill="#F5DB72"/>
<rect x="225" y="63" width="28" height="90" rx="9" fill="#C6B8DA"/><rect x="250" y="79" width="22" height="58" rx="8" fill="#F5DB72"/>
<path d="M159 102v12m10-12v12m10-12v12m10-12v12" fill="none"/></g>
<path d="m71 43 6-13m-14 4 20 5m185 121 6-13m-14 4 20 5" fill="none"/>
<path d="m119 174 8 6m115-146 7-7" fill="none"/>'''),
    'yoga': art('''<ellipse cx="176" cy="108" rx="102" ry="84" fill="#EAF0DF" stroke="none"/>
<rect x="76" y="170" width="200" height="12" rx="6" fill="#C6B8DA"/>
<circle cx="177" cy="54" r="16" fill="#F5DB72"/><path d="M163 46q0-15 15-15 15 0 16 17l-11-4-8 3Z" fill="#171A14"/>
<path d="M165 77h24l10 50h-47Z" fill="#C6B8DA"/>
<path d="m163 84-23 28-31-16m81-12 23 28 31-16" fill="none" stroke-width="10"/>
<path d="M153 127q-45 11-37 29 7 15 59-4 53 19 62 5 12-19-39-30" fill="#F5DB72"/>
<path d="m138 153 37-11 39 12" fill="none"/>
<path d="m82 73 7-13m-15 4 20 5m174-11 6-13m-14 4 20 5" fill="none"/>'''),
    'cardio': art('''<ellipse cx="176" cy="108" rx="102" ry="84" fill="#EAF0DF" stroke="none"/>
<g transform="rotate(-10 178 111)"><path d="m120 54 43 18-10 24q36 28 80 30 28 2 32 26H98q-9-19 1-49Z" fill="#C6B8DA"/>
<path d="M119 54q-5 29 34 42l10-24Z" fill="white"/><path d="m109 111 28 23h77q-33-9-61-38" fill="#F5DB72"/>
<path d="m167 107 10-11m3 18 9-11m4 16 9-10" fill="none" stroke-width="4"/>
<path d="M97 152h168v11q-77 14-168 0Z" fill="white"/>
<path d="M114 162v7m20-7v9m21-9v11m21-11v11m21-11v10m21-10v9m20-9v7" fill="none"/></g>
<path d="M77 86H54m29 15H64m177-51 9-13m-18 5 22 5" fill="none"/>''')
}

PAGES = [
    dict(number=2, title='INFORMATION', subtitle=['A little movement. A lasting change.', 'Find a routine that feels right for you.'],
         cards=[('target', 'Made for you', ['Workouts matched to your goals,', 'fitness level and the way you', 'like to move.']),
                ('calendar', 'Fits your day', ['At home or on the go. Choose', 'a short session and make room', 'for movement in your day.']),
                ('progress', 'See your progress', ['Keep track of completed sessions,', 'celebrate small wins and build', 'a routine that lasts.'])],
         left='Back to home', right='Explore plans', footer='Your pace. Your space. Your progress.'),
    dict(number=4, title='ABOUT APP', subtitle=['Your next good habit starts here.', 'Three simple steps from a goal to a routine.'],
         cards=[('goals', 'Set your goal', ['Tell us what you want to work on.', 'Choose your level and how much', 'time you have for yourself.']),
                ('phone', 'Find your workout', ['Follow clear exercise guides', 'and discover sessions that fit', 'your mood, space and schedule.']),
                ('trophy', 'Build your habit', ['Save your activity, follow your', 'progress and take the next step', 'when you feel ready.'])],
         left='View plans', right='Find a workout', footer='Small steps. Stronger you.'),
    dict(number=5, title='TRAINING CATEGORIES', subtitle=['Different ways to move. One place to begin.', 'Choose what feels good today.'],
         cards=[('strength', 'Strength', ['Build strength with controlled', 'full-body sessions. Start with', 'bodyweight or add equipment.']),
                ('yoga', 'Yoga & mobility', ['Slow down, stretch and reconnect.', 'Explore gentle flows for balance,', 'flexibility and everyday movement.']),
                ('cardio', 'Cardio', ['Get moving with energising', 'sessions. Choose your intensity', 'and find your own rhythm.'])],
         left='About FitMe', right='See the results', footer='Move your way. Feel the difference.')
]


def rect(name, x, y, w, h, fill, radius=0, stroke=None):
    return dict(type='rect', name=name, x=x, y=y, w=w, h=h, fill=fill, radius=radius, stroke=stroke)


def text(name, x, y, w, value, size=18, weight=400, color=INK, align='LEFT', line=None):
    return dict(type='text', name=name, x=x, y=y, w=w, h=(line or 24)*len(value.split('\n')), text=value,
                size=size, weight=weight, color=color, align=align, line=line or 24)


def scene(p):
    n = [text('Section label',100,48,295,'FITME / MOVE YOUR WAY',16,500,MUTED),
         text('Section number',1150,48,190,f"0{p['number']} / 06",16,500,MUTED,'RIGHT'),
         text('Heading',310,96,820,p['title'],56,700,INK,'CENTER',72),
         text('Introduction',310,200,820,'\n'.join(p['subtitle']),20,400,MUTED,'CENTER',32)]
    for i, (icon,title,lines) in enumerate(p['cards']):
        x=100+i*420
        # A semantic card frame becomes a real Figma Frame, not a flattened image.
        children=[dict(type='svg',name=title+' / illustration',x=24,y=24,w=352,h=208,svg=ART[icon]),
                  rect('Step badge',24,240,48,32,YELLOW if i!=1 else PURPLE,16),
                  text('Step',24,240,48,f'0{i+1}',16,500,INK,'CENTER',32),
                  text('Card heading',24,288,352,title,28,600,INK,line=40),
                  text('Description',24,344,352,'\n'.join(lines),20,400,MUTED,line=24)]
        n.append(dict(type='frame',name=f'{i+1:02d} / {title}',x=x,y=304,w=400,h=448,fill='#FFFFFF',radius=24,stroke='#707B61',children=children))
    for x,label,key in [(310,p['left'],'previous'),(940,p['right'],'next')]:
        n.append(dict(type='button',name=key,x=x,y=864,w=190,h=48,fill='#FFFFFF',radius=8,stroke=INK,
                      label=label,target=(p['number']-1 if key=='previous' else p['number']+1)))
    n += [text('Signature',625,872,190,'FitMe',24,600,INK,'CENTER',32),
          text('Closing line',310,944,820,p['footer'],18,400,MUTED,'CENTER',24)]
    return dict(number=p['number'],name=f"0{p['number']} / {p['title']}",w=1440,h=1024,fill=BG,children=n)


def svg_node(n):
    x,y,w,h = n['x'],n['y'],n['w'],n['h']
    label=escape(n['name'],quote=True)
    if n['type']=='svg':
        return f'<g id="{label}" transform="translate({x} {y})">'+n['svg']+'</g>'
    if n['type']=='text':
        anchor={'LEFT':'start','CENTER':'middle','RIGHT':'end'}[n['align']]
        tx=x+({'LEFT':0,'CENTER':w/2,'RIGHT':w}[n['align']])
        # Explicit baseline, also used by the native Figma renderer via font metrics.
        lines=''.join(f'<tspan x="{tx}" y="{y+i*n["line"]+n["size"]*0.99}">{escape(s)}</tspan>' for i,s in enumerate(n['text'].split('\n')))
        return f'<text id="{label}" fill="{n["color"]}" font-family="Kantumruy Pro, Arial, sans-serif" font-size="{n["size"]}" font-weight="{n["weight"]}" text-anchor="{anchor}">{lines}</text>'
    stroke=f' stroke="{n["stroke"]}" stroke-width="1"' if n.get('stroke') else ''
    shape=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{n.get("radius",0)}" fill="{n["fill"]}"{stroke}/>'
    if n['type']=='frame':
        shape+=f'<g transform="translate({x} {y})">'+''.join(svg_node(c) for c in n['children'])+'</g>'
    if n['type']=='button':
        shape+=svg_node(text('Button label',x,y+8,w,n['label'],18,500,INK,'CENTER',32))
    return f'<g id="{label}">{shape}</g>'


SCENES=[scene(p) for p in PAGES]
if __name__=='__main__':
    (ROOT/'screens').mkdir(exist_ok=True)
    for s in SCENES:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1024" viewBox="0 0 1440 1024" role="img" aria-label="{s["name"]}"><title>{s["name"]}</title><rect width="1440" height="1024" fill="{BG}"/>'+''.join(svg_node(n) for n in s['children'])+'</svg>'
        (ROOT/'screens'/f'0{s["number"]}.svg').write_text(svg)
    (ROOT/'scenes.json').write_text(json.dumps(SCENES,ensure_ascii=False,indent=2))
    template=(ROOT/'plugin'/'template.js').read_text()
    (ROOT/'plugin'/'code.js').write_text(template.replace('/*__SCENES__*/[]',json.dumps(SCENES,ensure_ascii=False)))
    print('Built 3 SVG screens and the native Figma plugin.')
