// Source template. Run ../build.py after editing; code.js is the distributable.
const SCENES = /*__SCENES__*/[];
const BG = '#D0DFB8';
const INK = '#171A14';
const createdPages = [];
let running = false;
const ui = `<!doctype html><html lang="ru"><meta charset="utf-8"><style>
body{font:14px/1.5 Inter,Arial,sans-serif;padding:20px;background:#f7f8f3;color:#171a14}h1{font-size:23px;margin:0 0 8px}p{color:#4a5342}label{display:flex;gap:10px;align-items:flex-start;margin:20px 0}button{width:100%;padding:13px;border:1px solid #171a14;background:#d0dfb8;border-radius:8px;font-weight:600;cursor:pointer}button:disabled{opacity:.5}small{display:block;margin-top:16px;color:#4a5342}#status{white-space:pre-wrap}</style>
<h1>FitMe · недостающие экраны</h1><p>Добавит экраны 2, 4 и 5 на новую страницу. Текст, карточки и векторные иллюстрации можно редактировать.</p>
<label><input type="checkbox" id="originals" checked><span>Также добавить копии экранов 1, 3 и 6 с небольшими правками заголовков и сетки</span></label>
<button id="create">Добавить макеты</button><p id="status" role="status"></p><small>Оригиналы не меняются. Нет сетевых запросов. Если исходные экраны не найдутся, будут созданы только 2, 4 и 5.</small>
<script>document.getElementById('create').onclick=()=>{document.getElementById('create').disabled=true;document.getElementById('status').textContent='Создаю слои…';parent.postMessage({pluginMessage:{type:'build',originals:document.getElementById('originals').checked}},'*')};onmessage=e=>{const m=e.data.pluginMessage;if(!m)return;document.getElementById('status').textContent=m.text;if(m.error)document.getElementById('create').disabled=false;else if(m.done)document.getElementById('create').textContent='Готово — можно закрыть окно'}</script></html>`;
figma.showUI(ui, {width:420,height:440,themeColors:true});

function rgb(hex) {
  return {r:parseInt(hex.slice(1,3),16)/255,g:parseInt(hex.slice(3,5),16)/255,b:parseInt(hex.slice(5,7),16)/255};
}
function paint(hex) { return [{type:'SOLID',color:rgb(hex)}]; }
function grid() {
  return [{pattern:'COLUMNS',alignment:'STRETCH',count:12,gutterSize:20,offset:100,
    visible:false,color:{r:0.25,g:0.35,b:0.2,a:0.12}}];
}
let fontFamily = 'Kantumruy Pro';
let styles = {};
async function loadFonts() {
  const candidates=['Kantumruy Pro','Inter'];
  const available=await figma.listAvailableFontsAsync();
  for(const family of candidates) {
    const names=available.filter(f=>f.fontName.family===family).map(f=>f.fontName);
    if(!names.length)continue;
    const choose = priorities => priorities.map(p=>names.find(n=>n.style===p)).find(Boolean)||names[0];
    const chosen={400:choose(['Regular','Medium']),500:choose(['Medium','Regular']),
      600:choose(['SemiBold','Semi Bold','Medium','Bold']),700:choose(['Bold','SemiBold','Semi Bold','Medium'])};
    try {
      await Promise.all(Object.values(chosen).map(f=>figma.loadFontAsync(f)));
      fontFamily=family;styles=chosen;return;
    } catch (_) { /* Try Inter if the document font is not usable. */ }
  }
  throw Error('Не удалось загрузить Kantumruy Pro или Inter. Установите шрифт из папки fonts, перезапустите Figma и попробуйте снова.');
}
function base(n,s) { n.name=s.name;n.resize(s.w,s.h);n.x=s.x;n.y=s.y;return n; }
function textNode(s,parent) {
  const n=figma.createText();parent.appendChild(n);
  n.fontName=styles[s.weight]||styles[400];n.fontSize=s.size;
  n.lineHeight={unit:'PIXELS',value:s.line};n.fills=paint(s.color);
  n.characters=s.text;n.textAlignHorizontal=s.align;
  n.resize(s.w,Math.max(1,s.h));n.textAutoResize='HEIGHT';
  n.x=s.x;n.y=s.y;n.name=s.name;
  return n;
}
const links=[];
function render(s,parent) {
  if(s.type==='text')return textNode(s,parent);
  if(s.type==='svg') {
    const n=figma.createNodeFromSvg(s.svg);parent.appendChild(n);return base(n,s);
  }
  if(s.type==='frame'||s.type==='button') {
    const n=figma.createFrame();parent.appendChild(n);base(n,s);
    n.fills=paint(s.fill);n.cornerRadius=s.radius||0;n.clipsContent=false;
    if(s.stroke){n.strokes=paint(s.stroke);n.strokeWeight=1;}
    if(s.type==='frame')s.children.forEach(c=>render(c,n));
    else {
      textNode({name:'Label',x:0,y:8,w:s.w,h:32,text:s.label,size:18,weight:500,color:INK,align:'CENTER',line:32},n);
      links.push({node:n,target:s.target});
    }
    return n;
  }
  const n=figma.createRectangle();parent.appendChild(n);base(n,s);
  n.fills=paint(s.fill);n.cornerRadius=s.radius||0;
  if(s.stroke){n.strokes=paint(s.stroke);n.strokeWeight=1;}
  return n;
}
function green(n) {
  if(n.type!=='FRAME'||Math.abs(n.width-1440)>1||!Array.isArray(n.fills))return false;
  return n.fills.some(f=>f.type==='SOLID'&&Math.abs(f.color.r-208/255)<.015&&Math.abs(f.color.g-223/255)<.015&&Math.abs(f.color.b-184/255)<.015);
}
async function sources() {
  // This ID was read from the supplied file. Validate it before using its page.
  let hero = await figma.getNodeByIdAsync('3015:2');
  if(!hero||!green(hero)||!hero.findOne(n=>n.type==='TEXT'&&n.characters.includes('FitMe:'))) {
    hero=figma.currentPage.findOne(n=>green(n)&&n.findOne(c=>c.type==='TEXT'&&c.characters.includes('FitMe:')));
  }
  if(!hero)return [];
  const parent=hero.parent;
  return parent.children.filter(n=>green(n)&&Math.abs(n.x-hero.x)<8&&n.y>=hero.y)
    .sort((a,b)=>a.y-b.y).slice(0,6);
}
async function polish(clone,num) {
  clone.name=({'1':'01 / HOME','3':'03 / TARIFF SELECTION','6':'06 / RESULTS OF THE TRAINING'})[num]+' · corrected copy';
  clone.fills=paint(BG);clone.layoutGrids=grid();
  const titleMatch={1:/FitMe: workouts/i,3:/TARIFF SELECTION/i,6:/RESULTS OF THE TRAINING/i};
  const title=clone.findOne(n=>n.type==='TEXT'&&titleMatch[num].test(n.characters));
  if(!title||title.parent!==clone||title.fontName===figma.mixed)return;
  await figma.loadFontAsync(title.fontName);
  // Keep the original font, size, content and composition. Only align its box.
  const width=num===1?1240:820;
  title.resize(width,title.height);title.textAutoResize='HEIGHT';
  title.x=num===1?100:310;title.y=Math.round(title.y/8)*8;
  title.textAlignHorizontal='CENTER';
}
figma.ui.onmessage=async message=>{
  if(message.type!=='build'||running)return;
  running=true;
  let page=null;
  try {
    await loadFonts();
    const original=message.originals?await sources():[];
    page=figma.createPage();createdPages.push(page);page.name='FitMe · дополнение и правки';
    const frames={};
    for(const scene of SCENES) {
      const frame=figma.createFrame();page.appendChild(frame);frame.name=scene.name;
      frame.resize(scene.w,scene.h);frame.x=0;frame.y=(scene.number-1)*1120;
      frame.fills=paint(scene.fill);frame.layoutGrids=grid();frame.clipsContent=true;
      scene.children.forEach(s=>render(s,frame));frames[scene.number]=frame;
    }
    const warnings=[];
    for(const num of [1,3,6]) {
      if(!message.originals)break;
      const source=original[num-1];
      if(!source) { warnings.push('Не найден оригинал '+num+'.');continue; }
      const clone=source.clone();page.appendChild(clone);frames[num]=clone;
      clone.x=0;clone.y=(num-1)*1120;
      try { await polish(clone,num); }
      catch(e) { warnings.push('Копия '+num+': шрифт заголовка недоступен, выравнивание не изменено.'); }
    }
    // Link navigation only on NEW screens. Cloned source interactions are untouched.
    for(const link of links) {
      if(!frames[link.target])continue;
      try {
        await link.node.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{
          type:'NODE',destinationId:frames[link.target].id,navigation:'NAVIGATE',transition:null,
          preserveScrollPosition:false}]}]);
      } catch(e) { warnings.push('Не удалось настроить один из переходов прототипа.'); }
    }
    await figma.setCurrentPageAsync(page);
    figma.currentPage.selection=[frames[2]];
    figma.viewport.scrollAndZoomIntoView([frames[2]]);
    const lines=['Готово: добавлены экраны 2, 4, 5.',
      message.originals?'Копий оригиналов: '+Object.keys(frames).filter(n=>[1,3,6].includes(Number(n))).length+'.':'',
      'Оригиналы не изменены.',fontFamily==='Inter'?'Использован резервный шрифт Inter. Установите Kantumruy Pro для точного совпадения.':'Шрифт: Kantumruy Pro.',...new Set(warnings)].filter(Boolean);
    figma.ui.postMessage({done:true,text:lines.join('\n')});
    figma.notify('FitMe: макеты добавлены на новую страницу');
  } catch(e) {
    if(page&&!page.removed)page.remove();
    links.length=0;running=false;
    figma.ui.postMessage({error:true,text:'Не удалось создать макеты: '+String(e.message||e)});
  }
};
