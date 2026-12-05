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

CATEGORY_CARDS = [
    ('strength', 'Strength', ['Build strength with controlled', 'full-body sessions. Start with', 'bodyweight or add equipment.']),
    ('yoga', 'Yoga & mobility', ['Slow down, stretch and reconnect.', 'Explore gentle flows for balance,', 'flexibility and everyday movement.']),
    ('cardio', 'Cardio', ['Get moving with energising', 'sessions. Choose your intensity', 'and find your own rhythm.'])
]


def rect(name, x, y, w, h, fill, radius=0, stroke=None):
    return dict(type='rect', name=name, x=x, y=y, w=w, h=h, fill=fill, radius=radius, stroke=stroke)


def text(name, x, y, w, value, size=18, weight=400, color=INK, align='LEFT', line=None):
    return dict(type='text', name=name, x=x, y=y, w=w, h=(line or 24)*len(value.split('\n')), text=value,
                size=size, weight=weight, color=color, align=align, line=line or 24)


def svg(name,x,y,w,h,content):
    return dict(type='svg',name=name,x=x,y=y,w=w,h=h,svg=content)


def artwork(w,h,content):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{content}</g></svg>'


RUNNER=artwork(505,576,'''<ellipse cx="250" cy="295" rx="229" ry="224" fill="#E5EDDA" stroke="none"/>
<path d="M64 505h371" fill="none"/><path d="M108 483q-32-67-47-54 21 5 28 52m18 3q-7-69 18-64-3 29-18 64" fill="#C6B8DA"/>
<circle cx="287" cy="153" r="28" fill="#F5DB72"/><path d="M260 148q-6-38 26-36 35 0 32 35l-17-14-18 8Z" fill="#171A14"/>
<path d="m263 190 41 18-35 116-69-30Z" fill="#F5DB72"/>
<path d="m273 212-67 38-49-41m142 20 49 43 48-19" fill="none" stroke-width="21"/>
<path d="m203 294 66 30-57 76-73 73-25-20 67-85 34-55m55 8 64 65 42 84-29 12-52-77-61-35" fill="#C6B8DA"/>
<path d="m111 451 31 22-7 22h-61q-8-12 14-23Zm235 19 31-9 26 22q8 14-9 16l-44-6Z" fill="white"/>
<path d="m75 133 9-20m-23 7 30 7m318 43 10-21m-24 6 31 8M139 101l-7-18M400 382l20 5" fill="none"/>
<circle cx="125" cy="321" r="9" fill="#F5DB72" stroke="none"/>''')

PHONE=artwork(400,560,'''<ellipse cx="200" cy="286" rx="198" ry="226" fill="#E5EDDA" stroke="none"/>
<g transform="translate(16 22.4) scale(.92) rotate(-5 200 280)"><rect x="60" y="4" width="280" height="552" rx="46" fill="#171A14"/>
<rect x="70" y="14" width="260" height="532" rx="37" fill="white"/>
<rect x="143" y="16" width="114" height="24" rx="12" fill="#171A14"/>
<path d="M98 72h85m-85 20h137" stroke-width="5" fill="none"/>
<rect x="94" y="119" width="212" height="224" rx="20" fill="#C6B8DA"/>
<circle cx="205" cy="162" r="17" fill="#F5DB72"/>
<path d="m193 187 27 6-12 78-36-6Z" fill="#F5DB72"/>
<path d="m198 196-36 34-25-20m77-9 30 30 29-22" fill="none" stroke-width="10"/>
<path d="m173 265 35 6-20 47h-28l19-36m26-11 36 33-15 17-41-27" fill="#E5EDDA"/>
<path d="M112 365h114m-114 20h162" fill="none" stroke-width="4"/>
<circle cx="126" cy="433" r="20" fill="#F5DB72"/><path d="m117 433 6 6 12-14" fill="none"/>
<path d="M165 425h101m-101 18h70m-54 73h39" fill="none" stroke-width="4"/>
<path d="M99 480h202" fill="none"/></g>''')

CHART=artwork(715,272,'''<path d="M40 16v208h645M40 64h645M40 112h645M40 160h645" fill="none" stroke="#89977A" stroke-width="1"/>
<path d="m40 200 92-31 92 14 92-57 92 15 92-57 92 16 93-68v192H40Z" fill="#E6E8BF" stroke="none"/>
<path d="m40 200 92-31 92 14 92-57 92 15 92-57 92 16 93-68" fill="none" stroke-width="4"/>
<circle cx="132" cy="169" r="6" fill="#C6B8DA"/><circle cx="316" cy="126" r="6" fill="#C6B8DA"/><circle cx="500" cy="84" r="6" fill="#C6B8DA"/><circle cx="685" cy="32" r="10" fill="#F5DB72"/>
<path d="M40 224v8m215-8v8m215-8v8m215-8v8" fill="none"/>''')


def header(title,subtitle):
    return [text('Heading',310,96,820,title,56,700,INK,'CENTER',72),
            text('Introduction',310,200,820,subtitle,20,400,MUTED,'CENTER',32)]


def finish(number,title,height,nodes,content_bottom):
    return dict(number=number,name=f'0{number} / {title}',w=1440,h=height,fill=BG,
                contentTop=96,contentBottom=content_bottom,children=nodes)


def information():
    n=header('INFORMATION','A little movement. A lasting change.\nFind a routine that feels right for you.')
    n += [svg('Simple movement illustration',100,320,505,576,RUNNER),
          text('Editorial heading',730,320,610,'Built around you.',32,600,line=48),
          text('Editorial body',730,392,610,'Make room for movement without changing\nyour whole day. Choose a session, find your\npace and build a routine one step at a time.',20,400,MUTED,line=32),
          rect('Text divider',730,520,610,1,'#879577')]
    for y,num,title,desc in [
        (552,'01','Made for you','Start with your goals and your current level.\nFind a comfortable place to begin.'),
        (680,'02','Fits your day','Move at home or on the go. Short sessions\nmake it easier to stay consistent.'),
        (808,'03','See your progress','Keep track of completed workouts and\nnotice the small steps adding up.')]:
        n += [text('List number '+num,730,y,85,num,24,500,line=32),
              text('List heading '+num,835,y,505,title,24,600,line=32),
              text('List body '+num,835,y+40,505,desc,20,400,MUTED,line=24)]
    # Last text ends at 896; the frame continues exactly 96 px further.
    return finish(2,'INFORMATION',992,n,896)


def about():
    n=header('ABOUT APP','Your next good habit starts here.\nThree simple steps from a goal to a routine.')
    n += [svg('App illustration',205,320,400,560,PHONE)]
    for y,num,title,desc in [
        (336,'01','Set your goal','Choose what you want to work on,\nyour experience level and the time\nyou would like to spend moving.'),
        (512,'02','Find your workout','Explore sessions for strength, mobility\nand cardio. Follow a clear guide and\nmove at a pace that feels right.'),
        (688,'03','Build your habit','Save your activity and follow your\nprogress. Come back when you are\nready for your next small step.')]:
        n += [text('Step number '+num,730,y,85,num,40,500,line=48),
              text('Step heading '+num,835,y,505,title,28,600,line=40),
              text('Step body '+num,835,y+56,505,desc,20,400,MUTED,line=24)]
    n += [text('Closing line',730,848,610,'Small steps. Stronger you.',20,500,INK,line=32)]
    return finish(4,'ABOUT APP',976,n,880)


def categories():
    n=header('TRAINING CATEGORIES','Different ways to move. One place to begin.\nChoose what feels good today.')
    for i,(icon,title,lines) in enumerate(CATEGORY_CARDS):
        children=[svg(title+' / illustration',24,24,352,208,ART[icon]),
                  rect('Step badge',24,240,48,32,YELLOW if i!=1 else PURPLE,16),
                  text('Step',24,240,48,f'0{i+1}',16,500,INK,'CENTER',32),
                  text('Card heading',24,288,352,title,28,600,INK,line=40),
                  text('Description',24,344,352,'\n'.join(lines),20,400,MUTED,line=24)]
        n.append(dict(type='frame',name=f'{i+1:02d} / {title}',x=100+i*420,y=304,w=400,h=448,
                      fill='#FFFFFF',radius=24,stroke='#707B61',children=children))
    return finish(5,'TRAINING CATEGORIES',848,n,752)


def footer():
    # Standalone SVG reconstruction. The plugin can replace it with the original footer.
    c=[text('Footer brand',100,40,295,'FitMe',32,600,line=40),
       text('Footer tagline',100,96,295,'Move your way.\nFeel the difference.',18,400,INK,line=24)]
    for x,w,heading,lines in [(520,295,'Explore','About app\nTraining categories'),
                               (835,295,'Your activity','Training plans\nYour progress'),
                               (1150,190,'Information','Privacy policy\nTerms of use')]:
        c += [text('Footer '+heading,x,40,w,heading,20,600,line=32),
              text('Footer links '+heading,x,88,w,lines,18,400,INK,line=32)]
    c += [rect('Footer divider',100,184,1240,1,'#6B795A'),
          text('Footer copyright',100,208,1240,'© FitMe · Student design concept',16,400,INK,line=24)]
    return dict(type='frame',name='Footer',role='footer',x=0,y=928,w=1440,h=264,
                fill='#A7B58F',radius=0,children=c)


def results():
    n=header('RESULTS OF THE TRAINING','Every session is a small step forward.\nSee how a little consistency can add up.')
    n += [text('Sample data label',100,320,400,'EXAMPLE / FOUR WEEKS',16,500,MUTED,line=24),
          text('Completed sessions value',100,368,400,'12',80,600,line=96),
          text('Completed sessions label',100,480,400,'sessions completed',20,400,MUTED,line=24),
          rect('Statistics divider',100,536,400,1,'#879577'),
          text('Weekly activity value',100,568,400,'3',80,600,line=96),
          text('Weekly activity label',100,680,400,'active days per week',20,400,MUTED,line=24),
          text('Statistics explanation',100,736,400,'A steady routine is built over time.\nFollow your own progress, not\nsomeone else’s pace.',20,400,MUTED,line=32),
          text('Chart heading',625,320,715,'A little more consistent.',32,600,line=48),
          text('Chart introduction',625,392,715,'Illustrative activity trend across four weeks',20,400,MUTED,line=32),
          svg('Activity trend illustration',625,448,715,272,CHART)]
    for x,label,align in [(625,'Week 1','LEFT'),(835,'Week 2','LEFT'),(1045,'Week 3','LEFT'),(1255,'Week 4','RIGHT')]:
        n.append(text('Chart axis '+label,x,728,85,label,16,400,MUTED,align,line=24))
    n += [text('Chart note',625,784,715,'Example data — not a guaranteed training result.',18,400,MUTED,line=24),
          text('Chart caption',625,808,715,'Your pace. Your progress.',18,500,INK,line=24),footer()]
    s=finish(6,'RESULTS OF THE TRAINING',1192,n,832)
    s['footerTop']=928
    return s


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


SCENES=[information(),about(),categories(),results()]
if __name__=='__main__':
    (ROOT/'screens').mkdir(exist_ok=True)
    for s in SCENES:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="{s["h"]}" viewBox="0 0 1440 {s["h"]}" role="img" aria-label="{s["name"]}"><title>{s["name"]}</title><rect width="1440" height="{s["h"]}" fill="{BG}"/>'+''.join(svg_node(n) for n in s['children'])+'</svg>'
        (ROOT/'screens'/f'0{s["number"]}.svg').write_text(svg)
    (ROOT/'scenes.json').write_text(json.dumps(SCENES,ensure_ascii=False,indent=2))
    template=(ROOT/'plugin'/'template.js').read_text()
    (ROOT/'plugin'/'code.js').write_text(template.replace('/*__SCENES__*/[]',json.dumps(SCENES,ensure_ascii=False)))
    print('Built revision 2: screens 2, 4, 5, 6; native Figma importer.')
