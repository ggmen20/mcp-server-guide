// Local six-screen wireframe importer. Creates a NEW page only.
// Does not find, clone, rename, resize, recolor or remove existing design nodes.
const SCENES=/*__SCENES__*/[];
const html=`<style>body{font:14px/1.5 Inter,Arial,sans-serif;padding:16px;color:#222}h1{font-size:20px}button{width:100%;padding:12px;border:1px solid #222;border-radius:8px;background:#222;color:white;font:inherit;cursor:pointer}button:disabled{opacity:.5}p{color:#555}pre{white-space:pre-wrap;font:12px/1.5 Arial}</style>
<h1>FitMe · 6 макетов по дизайну</h1>
<p>Новая страница с шестью чёрно-белыми макетами 1440 × 1024. Изображения заменены схемами. Цветной дизайн и старые макеты не меняются.</p>
<p>1 и 3 восстановлены по вашим скриншотам; 2, 4, 5 и 6 повторяют геометрию версии v5. Подвал шестого остаётся пустым: 185 px.</p>
<button id="build">Создать все 6 макетов</button><pre id="status"></pre>
<script>const b=document.getElementById('build'),s=document.getElementById('status');b.onclick=()=>{b.disabled=true;s.textContent='Создаю макеты…';parent.postMessage({pluginMessage:{type:'build'}},'*')};onmessage=e=>{const m=e.data.pluginMessage;if(m){s.textContent=m.text;b.disabled=false}};</script>`;
figma.showUI(html,{width:420,height:420});
let busy=false;
const styles={};
function paint(hex){const c=hex.replace('#','');return [{type:'SOLID',color:{r:parseInt(c.slice(0,2),16)/255,g:parseInt(c.slice(2,4),16)/255,b:parseInt(c.slice(4,6),16)/255}}];}
async function fonts(){
 const all=await figma.listAvailableFontsAsync();
 const family=['Kantumruy Pro','Inter','Arial'].find(f=>all.some(x=>x.fontName.family===f));
 if(!family)throw Error('Не найден доступный шрифт. Установите Kantumruy Pro из папки fonts.');
 for(const [weight,preferred] of [[400,'Regular'],[500,'Medium'],[600,'SemiBold'],[700,'Bold']]){
  const available=all.filter(x=>x.fontName.family===family);
  const name=(available.find(x=>x.fontName.style===preferred)||available.find(x=>x.fontName.style==='Regular')||available[0]).fontName;
  await figma.loadFontAsync(name);styles[weight]=name;
 }
 return family;
}
function render(s,parent){
 let n;
 if(s.type==='text'){
  n=figma.createText();parent.appendChild(n);n.fontName=styles[s.weight]||styles[400];
  n.fontSize=s.size;n.lineHeight={unit:'PIXELS',value:s.line};n.fills=paint(s.color);
  n.characters=s.text;n.textAlignHorizontal=s.align;n.resize(s.w,s.h);n.textAutoResize='NONE';
 }else{
  n=s.type==='svg'?figma.createNodeFromSvg(s.svg):s.type==='frame'?figma.createFrame():figma.createRectangle();
  parent.appendChild(n);n.resize(s.w,s.h);
  if(s.type!=='svg'){
   n.fills=paint(s.fill);n.cornerRadius=s.radius||0;
   if(s.stroke){n.strokes=paint(s.stroke);n.strokeWeight=s.strokeWidth||1;n.strokeAlign='INSIDE';}
   if(s.type==='frame'){n.clipsContent=true;s.children.forEach(c=>render(c,n));}
  }
 }
 n.name=s.name;n.x=s.x;n.y=s.y;return n;
}
figma.ui.onmessage=async m=>{
 if(m.type!=='build'||busy)return;
 busy=true;let page=null;const oldPage=figma.currentPage;
 try{
  const family=await fonts();
  page=figma.createPage();page.name='FitMe · 6 wireframes · from design';
  const frames=[];
  for(const s of SCENES){
   const f=figma.createFrame();page.appendChild(f);f.name=s.name;f.resize(s.w,s.h);
   f.x=0;f.y=(s.number-1)*1120;f.fills=paint('#FFFFFF');f.clipsContent=true;
   f.layoutGrids=[{pattern:'COLUMNS',alignment:'STRETCH',gutterSize:20,offset:100,count:12,visible:false,color:{r:0,g:0,b:0,a:.08}}];
   s.children.forEach(n=>render(n,f));frames.push(f);
  }
  await figma.setCurrentPageAsync(page);page.selection=frames;figma.viewport.scrollAndZoomIntoView(frames);
  const fallback=family==='Kantumruy Pro'?'':`\nРезервный шрифт ${family}: проверьте переносы строк.`;
  figma.ui.postMessage({text:'Готово: 6 макетов на новой странице. Исходные экраны не изменены.\n1/3 — по скриншотам; 2/4/5/6 — по v5. Подвал 6-го пустой.'+fallback});
 }catch(e){
  if(page){await figma.setCurrentPageAsync(oldPage);page.remove();}
  figma.ui.postMessage({error:true,text:String(e.message||e)});
 }finally{busy=false;}
};
