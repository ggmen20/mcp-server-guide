"""Offline six-screen review; controls are outside the wireframes."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
scenes=json.loads((ROOT/'scenes.json').read_text())
labels=['Главный экран','Информация','Тарифы','О приложении','Категории','Результаты']
tabs=''.join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="screen-{i}" aria-selected="{str(i==1).lower()}" tabindex="{0 if i==1 else -1}" data-screen="{i}">0{i} · {label}</button>' for i,label in enumerate(labels,1))
sections=[]
for s,label in zip(scenes,labels):
    i=s['number']
    svg=(ROOT/'screens'/f'0{i}.svg').read_text()
    # Prefix generated SVG IDs so the six embedded documents never duplicate IDs.
    import re
    svg=re.sub(r'id="([^"]+)"',lambda m:f'id="wire-{i}-{m[1]}"',svg)
    sections.append(f'<section id="screen-{i}" role="tabpanel" aria-labelledby="tab-{i}" {"" if i==1 else "hidden"}>{svg}</section>')
html='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FitMe · все 6 макетов по дизайну</title><style>
@font-face{font-family:'Kantumruy Pro';src:url('fonts/KantumruyPro.ttf') format('truetype');font-weight:100 900;font-display:swap}
*{box-sizing:border-box}body{margin:0;background:#eee;color:#222;font:15px/1.5 Arial,sans-serif}header,nav,aside{max-width:1504px;margin:auto;padding:24px 32px}header{display:flex;gap:20px;justify-content:space-between;align-items:center;flex-wrap:wrap}h1{font-size:24px;margin:0 0 4px}p{margin:0;color:#555}a{color:inherit;text-underline-offset:4px}.download{display:inline-block;padding:12px 20px;background:#222;color:#fff;text-decoration:none;border-radius:8px}nav{display:flex;gap:8px;flex-wrap:wrap;padding-top:0}button{font:inherit;color:#333;border:1px solid #aaa;border-radius:6px;background:white;padding:10px 14px;cursor:pointer}button[aria-selected=true]{background:#222;color:white;border-color:#222}a:focus-visible,button:focus-visible{outline:3px solid #555;outline-offset:3px}main{max-width:1440px;margin:auto;background:white;box-shadow:0 8px 30px #0001}section>svg{display:block;width:100%;height:auto}section[hidden]{display:none}aside{font-size:14px;color:#555}aside p+p{margin-top:10px}.grid main{background-image:repeating-linear-gradient(90deg,transparent,transparent 100px,#0001 100px,#0001 185px)}.grid section>svg{opacity:.8}@media(max-width:600px){header,nav,aside{padding-left:16px;padding-right:16px}h1{font-size:20px}}
</style></head><body><header><div><h1>FitMe · 6 макетов по дизайну</h1><p>Чёрно-белые схемы · 1440 × 1024 · цветной дизайн не изменён</p></div><a class="download" href="FitMe-Wireframes-6.zip" download>Скачать все 6 ↓</a></header><nav role="tablist" aria-label="Шесть макетов">'''+tabs+'''</nav><main>'''+''.join(sections)+'''</main><aside><p>Сохраняются композиция, тексты и элементы управления. Вместо изображений — серые блоки с крестом. Пустые 185 px снизу шестого не заполнены.</p><p>1 и 3 восстановлены по пользовательским скриншотам; точность до координаты слоя не подтверждена из-за лимита чтения Figma. 2, 4, 5 и 6 сохраняют координаты и тексты версии v5.</p><p><a href="README.md">Инструкция переноса</a> · SVG: '''+' · '.join(f'<a href="screens/0{i}.svg" download>0{i}</a>' for i in range(1,7))+'''</p></aside><script>
const tabs=[...document.querySelectorAll('[role=tab]')];
function select(index,focus=false){tabs.forEach((b,i)=>{const active=i===index;b.setAttribute('aria-selected',String(active));b.tabIndex=active?0:-1;document.getElementById('screen-'+b.dataset.screen).hidden=!active;if(active&&focus)b.focus()})}
tabs.forEach((b,i)=>{b.onclick=()=>select(i);b.onkeydown=e=>{let next;if(e.key==='ArrowRight')next=(i+1)%6;if(e.key==='ArrowLeft')next=(i+5)%6;if(e.key==='Home')next=0;if(e.key==='End')next=5;if(next!==undefined){e.preventDefault();select(next,true)}}});
</script></body></html>'''
# The review is also usable as a standalone unzipped folder.
(ROOT/'index.html').write_text(html)
print('Built local preview for all six wireframes.')
