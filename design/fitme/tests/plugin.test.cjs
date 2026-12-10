// Offline behavioural tests. This mock does not certify rendering in Figma.
const {test}=require('node:test');const assert=require('node:assert/strict');
const fs=require('fs'),vm=require('vm'),path=require('path');
const code=fs.readFileSync(path.join(__dirname,'../plugin/code.js'),'utf8');let seq=1;
class Node{
 constructor(type){this.id='test:'+seq++;this.type=type;this.children=[];this.width=100;this.height=100;this.x=0;this.y=0;this.fills=[];this.name='';this.visible=true;this.layoutMode='NONE';}
 appendChild(n){if(n.parent)n.parent.children.splice(n.parent.children.indexOf(n),1);this.children.push(n);n.parent=this;}
 resize(w,h){assert.ok(w>0&&h>0);this.width=w;this.height=h;}
 clone(){const n=new Node(this.type);for(const k of Object.keys(this)){if(['parent','children','id'].includes(k))continue;n[k]=structuredClone(this[k]);}for(const c of this.children)n.appendChild(c.clone());this.parent.appendChild(n);return n;}
 remove(){if(this.parent)this.parent.children.splice(this.parent.children.indexOf(this),1);this.removed=true;}
 get absoluteBoundingBox(){let x=this.x,y=this.y;let p=this.parent;while(p){x+=p.x;y+=p.y;p=p.parent;}return {x,y,width:this.width,height:this.height};}
}
function snapshot(n){const out={};for(const k of Object.keys(n)){if(k==='parent')continue;out[k]=k==='children'?n.children.map(snapshot):n[k];}return JSON.stringify(out);}
function setup({source=true,font='Kantumruy Pro',fail=false,footer=true,footerSiblings=false,autoLayout=false,fullBackground=false,failRender=false}={}){
 const root=new Node('DOCUMENT'),page=new Node('PAGE');root.appendChild(page);let hero,tariff;
 function text(parent,characters,x,y,w=1240,size=20){let t=new Node('TEXT');t.characters=characters;t.fontName={family:'Kantumruy Pro',style:'Regular'};t.fontSize=size;t.resize(w,32);t.x=x;t.y=y;parent.appendChild(t);return t;}
 if(source)for(const number of [1,3,6]){
  const f=new Node('FRAME');f.resize(1440,1024);f.x=-506;f.y=1696+1120*(number-1);f.fills=[{type:'SOLID',color:{r:208/255,g:223/255,b:184/255}}];page.appendChild(f);
  const titles={1:'FitMe: workouts that are right for you',3:'TARIFF SELECTION',6:'RESULTS OF THE TRAINING'};
  text(f,titles[number],100,137,1240,64);
  if(number===1){f.id='3015:2';hero=f;}
  if(number===3){
   tariff=f;if(autoLayout)f.layoutMode='VERTICAL';if(fullBackground){const bg=new Node('RECTANGLE');bg.name='Full frame background';bg.resize(1440,1024);bg.x=0;bg.y=0;f.appendChild(bg);}
   for(const x of [100,520,940]){const c=new Node('FRAME');c.name='Original tariff';c.resize(400,600);c.x=x;c.y=260;f.appendChild(c);text(c,'Tariff feature',24,80,352,12);}
  }
  if(number===6&&footer){
   if(footerSiblings){const bg=new Node('RECTANGLE');bg.name='Original footer background';bg.resize(1440,200);bg.x=0;bg.y=824;f.appendChild(bg);text(f,'Original footer copy',100,864,400,18);}
   else{const ft=new Node('FRAME');ft.name='Original Footer';ft.resize(1440,200);ft.x=0;ft.y=824;f.appendChild(ft);text(ft,'Original footer copy',100,40,400,18);}
  }
 }
 const before=snapshot(page),messages=[];
 const figma={root,currentPage:page,mixed:Symbol(),ui:{postMessage:m=>messages.push(m)},showUI(){},notify(){},viewport:{scrollAndZoomIntoView(){}},
  async listAvailableFontsAsync(){return fail?[]:['Regular','Medium','SemiBold','Bold'].map(style=>({fontName:{family:font,style}}));},async loadFontAsync(){},base64Decode:s=>Uint8Array.from(Buffer.from(s,'base64')),createImage(bytes){assert.ok(bytes.length>8);return {hash:'mock-image-hash'};},
  async getNodeByIdAsync(id){return hero&&hero.id===id?hero:null;},createFrame:()=>new Node('FRAME'),createText:()=>new Node('TEXT'),createRectangle:()=>new Node('RECTANGLE'),
  createNodeFromSvg(svg){if(failRender)throw Error('Simulated rendering error');assert.ok(svg.startsWith('<svg'));return new Node('SVG');},createPage(){const p=new Node('PAGE');root.appendChild(p);return p;},async setCurrentPageAsync(p){figma.currentPage=p;}};
 vm.runInNewContext(code,{figma,console:{log(){}}});return {root,page,before,messages,figma,hero,tariff};
}
test('v5 keeps every new screen 1440x1024, never edits/copies 1, and leaves footer blank',async()=>{
 const a=setup();await a.figma.ui.onmessage({type:'build',tariff:true});
 assert.equal(snapshot(a.page),a.before);assert.equal(a.root.children.length,2);
 const frames=a.figma.currentPage.children;assert.equal(frames.length,5);
 assert.ok(!frames.some(n=>n.name.startsWith('01')));
 for(const f of frames){assert.equal(f.width,1440);assert.equal(f.height,1024);}
 const copied=frames.find(n=>n.children.some(c=>c.characters==='TARIFF SELECTION'));
 assert.ok(copied);assert.equal(copied.children[0].y,137); // no automatic spacing edits
 const six=frames.find(n=>n.name.startsWith('06'));
 const slot=six.children.find(n=>n.name==='Footer placeholder · 185 px');
 assert.ok(slot);assert.equal(slot.y,839);assert.equal(slot.height,185);assert.equal(slot.children.length,0);
 assert.ok(!six.children.some(n=>n.name.includes('restored')));
 assert.match(a.messages.at(-1).text,/меньше 16 px: 12/);
 await a.figma.ui.onmessage({type:'build',tariff:true});assert.equal(a.root.children.length,2);
});
test('does not restore the source footer even if the old footer option is passed',async()=>{
 const a=setup({footerSiblings:true});await a.figma.ui.onmessage({type:'build',tariff:false,footer:true});
 assert.equal(snapshot(a.page),a.before);
 const six=a.figma.currentPage.children.find(n=>n.name.startsWith('06'));
 assert.equal(six.height,1024);assert.equal(six.children.filter(n=>n.name.includes('Footer')).length,1);
 assert.equal(six.children.find(n=>n.name.includes('Footer')).children.length,0);
});
test('standalone mode creates four fixed-size screens',async()=>{
 const a=setup({source:false});await a.figma.ui.onmessage({type:'build',tariff:true});
 assert.equal(a.figma.currentPage.children.length,4);assert.match(a.messages.at(-1).text,/тарифы не найдены/);
});
test('font fallback is disclosed',async()=>{
 const a=setup({font:'Inter'});await a.figma.ui.onmessage({type:'build',tariff:false});assert.match(a.messages.at(-1).text,/Резервный шрифт Inter/);
});
test('font error leaves source unchanged',async()=>{
 const a=setup({fail:true});await a.figma.ui.onmessage({type:'build',tariff:true});assert.equal(a.root.children.length,1);assert.equal(snapshot(a.page),a.before);assert.equal(a.messages.at(-1).error,true);
});
test('rendering failure removes partial page and leaves source unchanged',async()=>{
 const a=setup({failRender:true});await a.figma.ui.onmessage({type:'build',tariff:true});
 assert.equal(a.root.children.length,1);assert.equal(snapshot(a.page),a.before);assert.equal(a.messages.at(-1).error,true);
});
