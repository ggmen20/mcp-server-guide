// Source template; build.py embeds SCENES into code.js. No network access.
const SCENES = /*__SCENES__*/[];
const SOURCE_HERO_ID='3015:2'; // Observed in the supplied source file; always validated.
const BG='#D0DFB8';
let running=false;
let styles={};
let family='Kantumruy Pro';
const ui=`<!doctype html><html lang="ru"><meta charset="utf-8"><style>
body{font:14px/1.5 Arial,sans-serif;padding:20px;background:#f7f8f3;color:#171a14}h1{font-size:23px;margin:0 0 8px}p{color:#4a5342}label{display:flex;gap:10px;margin:16px 0}button{width:100%;padding:12px;border:1px solid #171a14;background:#d0dfb8;border-radius:8px;font-weight:600;cursor:pointer}button:disabled{opacity:.5}#status{white-space:pre-wrap;max-height:280px;overflow:auto}small{color:#4a5342}</style>
<h1>FitMe · правки v5</h1><p>Экраны 2, 4, 5 и 6 — строго 1440 × 1024. Использованы готовые изображения из вашего главного экрана. Снизу шестого — только пустое место 185 px.</p>
<label><input type="checkbox" id="tariff" checked>Добавить неизменённую копию тарифов и отчёт проверки</label>
<button id="run">Создать новую страницу</button><p id="status" role="status"></p><small>Экран 1 не копируется и не меняется. Другие оригиналы тоже не изменяются. Откройте Page 1 исходного файла перед запуском.</small>
<script>document.getElementById('run').onclick=()=>{document.getElementById('run').disabled=true;document.getElementById('status').textContent='Создаю макеты…';parent.postMessage({pluginMessage:{type:'build',tariff:document.getElementById('tariff').checked}},'*')};onmessage=e=>{let m=e.data.pluginMessage;if(!m)return;document.getElementById('status').textContent=m.text;if(m.error)document.getElementById('run').disabled=false;else document.getElementById('run').textContent='Готово'}</script></html>`;
figma.showUI(ui,{width:460,height:680});
function rgb(hex){return {r:parseInt(hex.slice(1,3),16)/255,g:parseInt(hex.slice(3,5),16)/255,b:parseInt(hex.slice(5,7),16)/255};}
function paint(hex){return [{type:'SOLID',color:rgb(hex)}];}
function grid(){return [{pattern:'COLUMNS',alignment:'STRETCH',count:12,gutterSize:20,offset:100,visible:false,color:{r:.25,g:.35,b:.2,a:.12}}];}
async function loadFonts(){
 const available=await figma.listAvailableFontsAsync();
 for(const f of ['Kantumruy Pro','Inter']){
  const names=available.filter(n=>n.fontName.family===f).map(n=>n.fontName);
  if(!names.length)continue;
  const choose=ps=>ps.map(p=>names.find(n=>n.style===p)).find(Boolean)||names[0];
  const chosen={400:choose(['Regular','Medium']),500:choose(['Medium','Regular']),600:choose(['SemiBold','Semi Bold','Medium','Bold']),700:choose(['Bold','SemiBold','Medium'])};
  try{await Promise.all(Object.values(chosen).map(n=>figma.loadFontAsync(n)));styles=chosen;family=f;return;}catch(_){}
 }
 throw Error('Установите Kantumruy Pro из папки fonts и перезапустите Figma.');
}
function walk(node,fn){for(const c of node.children||[]){if(c.visible===false)continue;fn(c);walk(c,fn);}}
function first(node,fn){let result=null;walk(node,n=>{if(!result&&fn(n))result=n;});return result;}
function textNode(s,parent){
 const n=figma.createText();parent.appendChild(n);n.fontName=styles[s.weight]||styles[400];n.fontSize=s.size;
 n.lineHeight={unit:'PIXELS',value:s.line};n.fills=paint(s.color);n.characters=s.text;n.textAlignHorizontal=s.align;
 n.resize(s.w,Math.max(1,s.h));n.textAutoResize='HEIGHT';n.x=s.x;n.y=s.y;n.name=s.name;return n;
}
function render(s,parent){
 if(s.type==='text')return textNode(s,parent);
 let n;
 if(s.type==='svg')n=figma.createNodeFromSvg(s.svg);
 else if(s.type==='frame')n=figma.createFrame();
 else n=figma.createRectangle();
 parent.appendChild(n);n.resize(s.w,s.h);n.x=s.x;n.y=s.y;n.name=s.name;
 if(s.type==='image'){
  const hash=figma.createImage(figma.base64Decode(s.data)).hash;
  n.fills=[{type:'IMAGE',imageHash:hash,scaleMode:'FIT'}];
 }else if(s.type!=='svg'){
  n.fills=paint(s.fill);n.cornerRadius=s.radius||0;
  if(s.stroke){n.strokes=paint(s.stroke);n.strokeWeight=s.strokeWidth||1;n.strokeAlign='INSIDE';}
  if(s.type==='frame'){n.clipsContent=false;s.children.forEach(c=>render(c,n));}
 }
 return n;
}
function green(n){return n.type==='FRAME'&&Math.abs(n.width-1440)<1&&Array.isArray(n.fills)&&n.fills.some(f=>f.visible!==false&&f.type==='SOLID'&&Math.abs(f.color.r-208/255)<.015&&Math.abs(f.color.g-223/255)<.015&&Math.abs(f.color.b-184/255)<.015);}
function isHero(n){return green(n)&&!!first(n,c=>c.type==='TEXT'&&/FitMe: workouts/i.test(c.characters));}
async function findSources(){
 let hero=await figma.getNodeByIdAsync(SOURCE_HERO_ID);
 if(!hero||!isHero(hero))hero=first(figma.currentPage,isHero);
 if(!hero)return {tariff:null,results:null};
 // Only the designer's right column. Never use the wireframes on the left.
 const column=hero.parent.children.filter(n=>green(n)&&Math.abs(n.x-hero.x)<8&&n!==hero);
 return {
  tariff:column.find(n=>!!first(n,c=>c.type==='TEXT'&&/TARIFF SELECTION/i.test(c.characters)))||null,
  results:column.find(n=>!!first(n,c=>c.type==='TEXT'&&/RESULTS OF THE TRAINING/i.test(c.characters)))||null
 };
}
function textAudit(frame){
 const sizes={};let mixed=false,count=0;
 walk(frame,n=>{if(n.type!=='TEXT')return;count++;if(typeof n.fontSize!=='number'){mixed=true;return;}sizes[n.fontSize]=(sizes[n.fontSize]||0)+1;});
 const issues=[];
 if(!count)issues.push('Текстовых слоёв нет: по SVG-контурам нельзя проверить кегль.');
 if(mixed)issues.push('Есть смешанные размеры шрифта — требуется ручная проверка.');
 const small=Object.keys(sizes).map(Number).filter(n=>n<16);
 if(small.length)issues.push('Найден текст меньше 16 px: '+small.join(', ')+'.');
 const candidates=Object.keys(sizes).map(Number).filter(n=>n>20&&n<=24);
 if(candidates.length)issues.push('Кегли '+candidates.join(', ')+' px допустимы как заголовки, но не основной текст.');
 return {sizes,issues};
}
function auditTariff(clone){
 const report=['Тарифы скопированы без изменений: размер '+clone.width+' × '+clone.height+' px.'];
 const visible=clone.children.filter(n=>n.visible!==false&&!(n.type==='RECTANGLE'&&Math.abs(n.x)<1&&Math.abs(n.y)<1&&n.width>=clone.width-1&&n.height>=clone.height-1));
 if(visible.length){
  const top=Math.min(...visible.map(n=>n.y));const bottom=clone.height-Math.max(...visible.map(n=>n.y+n.height));
  report.push('Внешние отступы тарифов по слоям: сверху '+top+' px, снизу '+bottom+' px.');
  if(Math.abs(top-96)>1||Math.abs(bottom-96)>1)report.push('Отступы отличаются от 96 px. Автоматически не менялись, чтобы сохранить размер и дизайн.');
 }
 const audit=textAudit(clone);report.push('Кегли тарифов: '+Object.keys(audit.sizes).join(', ')+' px.',...audit.issues);
 report.push('Сетка, внутренние интервалы и назначение кеглей тарифов требуют визуальной проверки.');return report;
}
figma.ui.onmessage=async msg=>{
 if(msg.type!=='build'||running)return;running=true;let page=null;
 try{
  await loadFonts();const source=msg.tariff?await findSources():{tariff:null};
  page=figma.createPage();page.name='FitMe · revision 5 · 1440x1024';const frames={};const report=[];
  for(const scene of SCENES){
   const f=figma.createFrame();page.appendChild(f);f.name=scene.name;f.resize(1440,1024);f.fills=paint(scene.fill);f.layoutGrids=grid();f.clipsContent=true;
   scene.children.forEach(n=>render(n,f));frames[scene.number]=f;
  }
  if(msg.tariff&&source.tariff){const c=source.tariff.clone();page.appendChild(c);frames[3]=c;report.push(...auditTariff(c));}
  else if(msg.tariff)report.push('Исходные тарифы не найдены. Экран 3 не менялся.');
  let y=0;for(const number of Object.keys(frames).map(Number).sort((a,b)=>a-b)){const f=frames[number];f.x=0;f.y=y;y+=f.height+96;}
  await figma.setCurrentPageAsync(page);figma.currentPage.selection=[frames[2]];figma.viewport.scrollAndZoomIntoView([frames[2]]);
  const lines=['Готово: новые экраны строго 1440 × 1024.',
   'Экран 1 не копировался и не изменялся. Оригиналы сохранены.',
   'На 6-м пустой слот: X 0, Y 839, W 1440, H 185. Никакого подвала не добавлено.',
   family==='Inter'?'Резервный шрифт Inter: установите Kantumruy Pro.':'Шрифт: Kantumruy Pro.',...report];
  console.log(lines.join('\n'));figma.ui.postMessage({done:true,text:lines.join('\n')});figma.notify('FitMe v5: макеты готовы');
 }catch(e){if(page&&!page.removed)page.remove();running=false;figma.ui.postMessage({error:true,text:'Не удалось создать макеты: '+String(e.message||e)});}
};
