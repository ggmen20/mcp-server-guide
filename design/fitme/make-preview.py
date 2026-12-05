"""Build a local review page. Preview controls are not part of the screen designs."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
scenes=json.loads((p/'scenes.json').read_text())
body=[]
for scene in scenes:
    number=scene['number']
    svg=(p/'screens'/f'0{number}.svg').read_text()
    grid='<g class="review-grid" pointer-events="none">'+''.join(f'<rect x="{100+105*i}" y="0" width="85" height="{scene["h"]}" fill="#74589B" opacity="0.14"/>' for i in range(12))+'</g>'
    svg=svg.rsplit('</svg>',1)[0]+grid+'</svg>'
    body.append(f'<section id="screen-{number}" class="screen" role="tabpanel" aria-labelledby="tab-{number}" {"" if number==2 else "hidden"}>{svg}</section>')
tabs=''.join(f'<button role="tab" id="tab-{s["number"]}" aria-controls="screen-{s["number"]}" aria-selected="{str(s["number"]==2).lower()}" tabindex="{0 if s["number"]==2 else -1}" data-screen="{s["number"]}">0{s["number"]} · '+{2:'Information',4:'About app',5:'Categories',6:'Results + empty slot'}[s['number']]+'</button>' for s in scenes)
links=' · '.join(f'<a href="screens/0{s["number"]}.svg" download>0{s["number"]}.svg</a>' for s in scenes)
html='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FitMe · правки v4</title><style>
@font-face{font-family:'Kantumruy Pro';src:url('fonts/KantumruyPro.ttf') format('truetype');font-weight:100 900;font-display:swap}
*{box-sizing:border-box}body{margin:0;background:#eef0e9;color:#171a14;font:15px/1.5 Arial,sans-serif}header{max-width:1440px;margin:auto;padding:28px 32px 16px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}h1{font-size:22px;font-weight:600;margin:0 0 4px}p{margin:0;color:#525c48}a{color:inherit;text-underline-offset:4px}.downloads{display:flex;gap:20px;align-items:center}.primary{background:#171a14;color:white;padding:12px 20px;border-radius:8px;text-decoration:none}nav{max-width:1440px;padding:0 32px 24px;margin:auto;display:flex;gap:8px;flex-wrap:wrap}.tabs{display:flex;gap:8px;flex-wrap:wrap}button{cursor:pointer;font:inherit;background:transparent;border:1px solid #a6b297;padding:10px 18px;border-radius:24px;color:#35402a}button[aria-selected=true]{background:#d0dfb8;border-color:#171a14;color:#171a14}button:focus-visible,a:focus-visible{outline:3px solid #74589b;outline-offset:3px}main{margin:0 auto 24px;max-width:1440px;box-shadow:0 12px 48px #26331b12}.screen>svg{width:100%;height:auto;display:block}.screen[hidden]{display:none}.review-grid{display:none}main.show-grid .review-grid{display:block}#grid-toggle{margin-left:auto}aside{max-width:1440px;padding:0 32px 32px;margin:auto;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;color:#525c48;font-size:13px}.notice{max-width:1376px;margin:0 auto 24px;padding:16px 20px;border:1px solid #c2c9b9;border-radius:10px;background:#f7f8f4;font-size:14px}.notice p+p{margin-top:8px}@media(max-width:600px){header{padding:20px 16px}nav{padding:0 16px 16px}.downloads{gap:16px}.primary{padding:8px 12px}.notice{margin:0 16px 20px}aside{padding:0 16px 24px}}
</style></head><body>
<header><div><h1>FitMe · правки v4</h1><p>Цветовые акценты · прежние размеры 1440 × 1024 · пустой слот подвала 185 px</p></div><div class="downloads"><a href="README.md">Как перенести</a><a class="primary" href="FitMe-Figma-v4.zip" download>Скачать v4 ↓</a></div></header>
<nav aria-label="Просмотр экранов"><div class="tabs" role="tablist" aria-label="Экраны">'''+tabs+'''</div><button id="grid-toggle" role="switch" aria-checked="false">Сетка · 12 колонок</button></nav><main>'''+''.join(body)+'''</main>
<aside><span>1440 px · поля 100 px · gutter 20 px · 1440 × 1024 у всех экранов</span><span>SVG: '''+links+'''</span></aside>
<div class="notice"><p><strong>Размеры возвращены: все новые экраны — 1440 × 1024.</strong> Добавлены только жёлтые и лавандовые акценты на 2, 4 и 6; тексты и координаты сохранены. Первый экран не меняется. В 2-м и 4-м нет иллюстраций; в карточках 5-го — только простые контурные значки. Кнопок нет.</p><p><strong>На 6-м нет моего подвала.</strong> Снизу пустое место 1440 × 185 px: X = 0, Y = 839. Вставьте туда свой подвал без изменения размера страницы.</p><p>Основной контент имеет отступ 96 px сверху и снизу (на 6-м — до пустой зоны). Из-за фиксированных 1024 и 185 последняя строка на 6-м находится на y = 719, заканчивается на 743; это точечное исключение из шага 8. Тарифы не перерисовываются и не меняют размер: плагин только копирует их и выводит отчёт.</p></div>
<script>
if(location.protocol==='file:')document.querySelector('.primary').hidden=true;
const gridToggle=document.getElementById('grid-toggle');gridToggle.onclick=()=>{const on=document.querySelector('main').classList.toggle('show-grid');gridToggle.setAttribute('aria-checked',on)};
const tabs=[...document.querySelectorAll('[role=tab]')];function select(n,focus=false){tabs.forEach(b=>{const active=b.dataset.screen===n;b.setAttribute('aria-selected',active);b.tabIndex=active?0:-1;document.getElementById('screen-'+b.dataset.screen).hidden=!active;if(active&&focus)b.focus()})}tabs.forEach((b,i)=>{b.addEventListener('click',()=>select(b.dataset.screen));b.addEventListener('keydown',e=>{let next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;if(e.key==='ArrowLeft')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();select(tabs[next].dataset.screen,true)}})});
</script></body></html>'''
(p/'index.html').write_text(html)
print('Built v4 preview: fixed-size screens and empty footer slot.')
