"""Create an offline, responsive review page for the three screens."""
from pathlib import Path
p=Path(__file__).resolve().parent
svgs={n:(p/'screens'/f'0{n}.svg').read_text() for n in [2,4,5]}
grid='<g class="review-grid" pointer-events="none">'+''.join(f'<rect x="{100+105*i}" y="0" width="85" height="1024" fill="#74589B" opacity="0.14"/>' for i in range(12))+'</g>'
# Insert only into the outer SVG, not into the embedded vector illustrations.
svgs={n:svg.rsplit('</svg>',1)[0]+grid+'</svg>' for n,svg in svgs.items()}
body='\n'.join(f'<section id="screen-{n}" class="screen" aria-label="Экран {n}" {"" if n==2 else "hidden"}>{svg}</section>' for n,svg in svgs.items())
html='''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FitMe — экраны 2, 4 и 5</title>
<style>
@font-face{font-family:'Kantumruy Pro';src:url('fonts/KantumruyPro.ttf') format('truetype');font-weight:100 900;font-display:swap}
*{box-sizing:border-box}body{margin:0;background:#eef0e9;color:#171a14;font:15px/1.5 Arial,sans-serif}header{max-width:1440px;margin:auto;padding:28px 32px 16px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}h1{font-size:22px;font-weight:600;margin:0 0 4px}p{margin:0;color:#525c48}a{color:inherit;text-underline-offset:4px}.downloads{display:flex;gap:20px;align-items:center}.primary{background:#171a14;color:white;padding:12px 20px;border-radius:8px;text-decoration:none}nav{max-width:1440px;padding:0 32px 24px;margin:auto;display:flex;gap:8px;flex-wrap:wrap}button{cursor:pointer;font:inherit;background:transparent;border:1px solid #a6b297;padding:10px 18px;border-radius:24px;color:#35402a}button[aria-selected=true]{background:#d0dfb8;border-color:#171a14;color:#171a14}button:focus-visible,a:focus-visible{outline:3px solid #74589b;outline-offset:3px}main{margin:0 auto 24px;max-width:1440px;box-shadow:0 12px 48px #26331b12}.screen svg{width:100%;height:auto;display:block}.screen[hidden]{display:none}.review-grid{display:none}main.show-grid .review-grid{display:block}#grid-toggle{margin-left:auto}aside{max-width:1440px;padding:0 32px 32px;margin:auto;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;color:#525c48;font-size:13px}.notice{max-width:1376px;margin:0 auto 24px;padding:16px 20px;border:1px solid #c2c9b9;border-radius:10px;background:#f7f8f4;font-size:14px}.notice p+p{margin-top:8px}@media(max-width:600px){header{padding:20px 16px}nav{padding:0 16px 16px}.downloads{gap:16px}.primary{padding:8px 12px}.notice{margin:0 16px 20px}aside{padding:0 16px 24px}}
</style></head><body>
<header><div><h1>FitMe · продолжение макета</h1><p>Три недостающих экрана в зелёной палитре оригинала</p></div><div class="downloads"><a href="README.md">Как перенести в Figma</a><a class="primary" href="FitMe-Figma.zip" download>Скачать комплект ↓</a></div></header>
<nav aria-label="Просмотр экранов"><div role="tablist" aria-label="Экраны" style="display:flex;gap:8px;flex-wrap:wrap"><button role="tab" id="tab-2" aria-controls="screen-2" aria-selected="true" data-screen="2">02 · Information</button><button role="tab" id="tab-4" aria-controls="screen-4" aria-selected="false" tabindex="-1" data-screen="4">04 · About app</button><button role="tab" id="tab-5" aria-controls="screen-5" aria-selected="false" tabindex="-1" data-screen="5">05 · Training categories</button></div><button id="grid-toggle" role="switch" aria-checked="false">Сетка · 12 колонок</button></nav>
<main>''' + body + '''</main>
<aside><span>1440 × 1024 · 12 колонок · Kantumruy Pro · #D0DFB8</span><span>Векторные файлы: <a href="screens/02.svg" download>02.svg</a> · <a href="screens/04.svg" download>04.svg</a> · <a href="screens/05.svg" download>05.svg</a></span></aside>
<div class="notice"><p><strong>Файл Figma пока не изменён.</strong> Комплект содержит SVG и локальный плагин: он создаёт редактируемые экраны и по желанию добавляет копии 1, 3 и 6 с аккуратным выравниванием заголовков. Оригиналы не затрагиваются.</p><p>Экраны 2, 4 и 5 проверены по присланным требованиям: ширина 1440 px, основной текст 16–20 px, заголовки на 8 колонок, карточки на 4. Кнопки и подписи тоже выровнены по сетке. Отступы внутри карточек и по вертикали кратны 8; поля 100 px и межколонник 20 px сохранены по заданию. Копии 1, 3 и 6 требуют визуальной проверки после запуска плагина.</p></div>
<script>
const gridToggle=document.getElementById('grid-toggle');gridToggle.onclick=()=>{const on=document.querySelector('main').classList.toggle('show-grid');gridToggle.setAttribute('aria-checked',on)};
const tabs=[...document.querySelectorAll('[role=tab]')];function select(n,focus=false){tabs.forEach(b=>{let active=b.dataset.screen===n;b.setAttribute('aria-selected',active);b.tabIndex=active?0:-1;document.getElementById('screen-'+b.dataset.screen).hidden=!active;if(active&&focus)b.focus()});}tabs.forEach((b,i)=>{b.addEventListener('click',()=>select(b.dataset.screen));b.addEventListener('keydown',e=>{let next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;if(e.key==='ArrowLeft')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();select(tabs[next].dataset.screen,true)}})});
</script></body></html>'''
# Screen panels also expose correct accessible tab semantics.
for n in [2,4,5]:
 html=html.replace(f'id="screen-{n}" class="screen"',f'id="screen-{n}" class="screen" role="tabpanel" aria-labelledby="tab-{n}"')
(p/'index.html').write_text(html)
print('Built offline preview.')
