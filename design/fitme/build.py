"""Build revision 4: fixed 1440x1024 screens, simple typography, empty footer slot."""
from pathlib import Path
from html import escape
import json

ROOT=Path(__file__).resolve().parent
BG='#D0DFB8'
INK='#171A14'
MUTED='#4A5342'

def rect(name,x,y,w,h,fill,radius=0,stroke=None):
    return dict(type='rect',name=name,x=x,y=y,w=w,h=h,fill=fill,radius=radius,stroke=stroke)

def text(name,x,y,w,value,size=20,weight=400,color=INK,align='LEFT',line=32):
    return dict(type='text',name=name,x=x,y=y,w=w,h=line*len(value.split('\n')),text=value,
                size=size,weight=weight,color=color,align=align,line=line)

def icon(name,paths):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="352" height="208" viewBox="0 0 352 208" aria-label="{name}"><g fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg>'

# Only a few plain, slightly irregular outlines. No people, detailed phones or scenes.
ICONS={
 'strength':icon('Strength','<path d="m111 105 130-2M101 67l23-1 2 78-24 2Zm-19 14 19-1 1 49-19 1Zm148-16 23 1-1 79-23-2Zm24 17 18 1-1 47-18-1"/>'),
 'yoga':icon('Yoga and mobility','<path d="M142 145c-15-49 3-84 69-93 15 53-2 91-69 93Z"/><path d="m133 160 57-80m-34 48-2-25m19 2 21-3"/>'),
 'cardio':icon('Cardio','<path d="M176 150c-17-15-66-45-61-75 4-25 38-29 61-2 19-27 53-24 59-1 8 31-42 64-59 78Z"/><path d="m124 107 26-1 12-17 15 35 13-20 37 1"/>')
}
CATEGORY_CARDS=[
 ('strength','Strength',['Build strength with controlled','full-body sessions. Start with','bodyweight or add equipment.']),
 ('yoga','Yoga & mobility',['Slow down, stretch and reconnect.','Explore gentle flows for balance,','flexibility and everyday movement.']),
 ('cardio','Cardio',['Get moving with energising','sessions. Choose your intensity','and find your own rhythm.'])
]

def header(title,subtitle):
    return [text('Heading',310,96,820,title,56,700,INK,'CENTER',72),
            text('Introduction',310,200,820,subtitle,20,400,MUTED,'CENTER',32)]

def scene(number,title,nodes,bottom=928):
    return dict(number=number,name=f'0{number} / {title}',w=1440,h=1024,fill=BG,
                contentTop=96,contentBottom=bottom,children=nodes)

def information():
    n=header('INFORMATION','A little movement. A lasting change.\nFind a routine that feels right for you.')
    n += [text('Editorial heading',100,352,505,'Move at\nyour own\npace.',64,500,line=80),
          text('Editorial body',100,648,505,'Make room for movement without\nchanging your whole day. Start small\nand build a routine that feels good.',20,400,MUTED,line=32)]
    for y,num,title,desc in [
        (352,'01','Made for you','Start with your goals and your current level.\nFind a comfortable place to begin.'),
        (552,'02','Fits your day','Move at home or on the go. Short sessions\nmake it easier to stay consistent.'),
        (752,'03','See your progress','Keep track of completed workouts and\nnotice the small steps adding up.')]:
        n += [text('List number '+num,730,y,85,num,24,500,line=32),
              text('List heading '+num,835,y,505,title,24,600,line=32),
              text('List body '+num,835,y+56,505,desc,20,400,MUTED,line=32)]
    n += [text('Closing line',310,904,820,'Start small. Keep moving.',18,400,MUTED,'CENTER',24)]
    return scene(2,'INFORMATION',n)

def about():
    n=header('ABOUT APP','Your next good habit starts here.\nThree simple steps from a goal to a routine.')
    for y,num,title,desc in [
        (336,'01','Set your goal','Choose what you want to work on, your level\nand the time you would like to spend moving.\nStart with what feels comfortable.'),
        (536,'02','Find your workout','Explore sessions for strength, mobility and cardio.\nFollow a clear exercise guide and move\nat a pace that feels right.'),
        (736,'03','Build your habit','Save your activity and follow your progress.\nCome back when you are ready for your next\nsmall step.')]:
        n += [text('Step number '+num,100,y,85,num,40,500,line=48),
              text('Step heading '+num,310,y,295,title,28,500,line=40),
              text('Step body '+num,730,y,610,desc,20,400,MUTED,line=32)]
    n += [text('Closing line',310,904,820,'Small steps. Stronger you.',18,400,MUTED,'CENTER',24)]
    return scene(4,'ABOUT APP',n)

def categories():
    n=header('TRAINING CATEGORIES','Different ways to move. One place to begin.\nChoose what feels good today.')
    for i,(key,title,lines) in enumerate(CATEGORY_CARDS):
        c=[dict(type='svg',name=title+' / simple icon',x=24,y=24,w=352,h=208,svg=ICONS[key]),
           rect('Step badge',24,240,48,32,'#F5DB72' if i!=1 else '#C6B8DA',16),
           text('Step',24,240,48,f'0{i+1}',16,500,INK,'CENTER',32),
           text('Card heading',24,288,352,title,28,600,line=40),
           text('Description',24,344,352,'\n'.join(lines),20,400,MUTED,line=24)]
        n.append(dict(type='frame',name=f'{i+1:02d} / {title}',x=100+i*420,y=400,w=400,h=448,
                      fill='#FFFFFF',radius=24,stroke='#707B61',children=c))
    n += [text('Closing line',310,896,820,'Choose the movement you enjoy.',20,400,MUTED,'CENTER',32)]
    return scene(5,'TRAINING CATEGORIES',n)

def results():
    n=header('RESULTS OF THE TRAINING','Every session is a small step forward.\nSee how a little consistency can add up.')
    for x,value,label,description in [
        (100,'12','sessions completed','Keep a simple record of the\nworkouts you have finished.\nEvery session counts.'),
        (520,'3','active days per week','A little regular movement can\nbecome part of your week.\nChoose a rhythm that suits you.'),
        (940,'4','weeks of activity','Look back at your routine\nand notice the small steps\nyou have taken.')]:
        n += [text('Statistic value '+value,x,328,400,value,56,500,line=72),
              text('Statistic label '+value,x,424,400,label,20,500,line=32),
              text('Statistic body '+value,x,488,400,description,20,400,MUTED,line=32)]
    n += [text('Results summary',310,616,820,'Follow your own progress, not someone else’s pace.\nA steady routine is built over time.',20,400,MUTED,'CENTER',32),
          # Fixed height 1024 and footer 185 force y=839 for the footer.
          # Exactly 96 px above it means the last text box ends at 743.
          text('Sample note',310,719,820,'Illustrative example — not a guaranteed training result.',16,400,MUTED,'CENTER',24),
          dict(type='frame',name='Footer placeholder · 185 px',role='footer-placeholder',
               x=0,y=839,w=1440,h=185,fill=BG,radius=0,children=[])]
    s=scene(6,'RESULTS OF THE TRAINING',n,bottom=743)
    s['footerTop']=839;s['footerHeight']=185
    return s

def svg_node(n):
    x,y,w,h=n['x'],n['y'],n['w'],n['h'];label=escape(n['name'],quote=True)
    if n['type']=='svg':return f'<g id="{label}" transform="translate({x} {y})">'+n['svg']+'</g>'
    if n['type']=='text':
        anchor={'LEFT':'start','CENTER':'middle','RIGHT':'end'}[n['align']]
        tx=x+{'LEFT':0,'CENTER':w/2,'RIGHT':w}[n['align']]
        lines=''.join(f'<tspan x="{tx}" y="{y+i*n["line"]+n["size"]*.99}">{escape(t)}</tspan>' for i,t in enumerate(n['text'].split('\n')))
        return f'<text id="{label}" fill="{n["color"]}" font-family="Kantumruy Pro, Arial, sans-serif" font-size="{n["size"]}" font-weight="{n["weight"]}" text-anchor="{anchor}">{lines}</text>'
    stroke=f' stroke="{n["stroke"]}" stroke-width="1"' if n.get('stroke') else ''
    shape=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{n.get("radius",0)}" fill="{n["fill"]}"{stroke}/>'
    if n['type']=='frame':shape+=f'<g transform="translate({x} {y})">'+''.join(svg_node(c) for c in n['children'])+'</g>'
    return f'<g id="{label}">{shape}</g>'

def add_accents(s):
    # Color-only revision. Existing text, geometry, icons and footer slot stay exact.
    yellow='#F5DB72'
    lavender='#C6B8DA'
    marks=[]
    if s['number']==2:
        marks.append(rect('Accent / pace highlight',100,568,190,24,lavender))
        for y,num,color in [(392,'01',yellow),(592,'02',lavender),(792,'03',yellow)]:
            marks.append(rect('Accent / list '+num,730,y,85,8,color))
    elif s['number']==4:
        for y,num,color in [(360,'01',yellow),(560,'02',lavender),(760,'03',yellow)]:
            marks.append(rect('Accent / step heading '+num,310,y,295,16,color))
    elif s['number']==6:
        for x,num,color in [(100,'12',yellow),(520,'3',lavender),(940,'4',yellow)]:
            marks.append(rect('Accent / statistic '+num,x,384,85,16,color))
    s['children']=marks+s['children']
    return s

SCENES=[add_accents(s) for s in [information(),about(),categories(),results()]]
if __name__=='__main__':
    for s in SCENES:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1024" viewBox="0 0 1440 1024" role="img" aria-label="{s["name"]}"><title>{s["name"]}</title><rect width="1440" height="1024" fill="{BG}"/>'+''.join(svg_node(n) for n in s['children'])+'</svg>'
        (ROOT/'screens'/f'0{s["number"]}.svg').write_text(svg)
    (ROOT/'scenes.json').write_text(json.dumps(SCENES,ensure_ascii=False,indent=2))
    template=(ROOT/'plugin/template.js').read_text()
    (ROOT/'plugin/code.js').write_text(template.replace('/*__SCENES__*/[]',json.dumps(SCENES,ensure_ascii=False)))
    print('Built v4: all four screens 1440 x 1024; empty 185 px footer slot.')
