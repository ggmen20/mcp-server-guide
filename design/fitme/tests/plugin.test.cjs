// Offline behavioural tests. This mock is not the Figma editor.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const code=fs.readFileSync(path.join(__dirname,'../plugin/code.js'),'utf8');
let seq=1;
class Node {
  constructor(type) { this.id='test:'+seq++;this.type=type;this.children=[];this.width=100;this.height=100;this.x=0;this.y=0;this.fills=[];this.name=''; }
  appendChild(n) { if(n.parent)n.parent.children.splice(n.parent.children.indexOf(n),1);this.children.push(n);n.parent=this; }
  resize(w,h){assert.ok(w>0&&h>0);this.width=w;this.height=h;}
  findOne(fn){for(const c of this.children){if(fn(c))return c;const deep=c.findOne(fn);if(deep)return deep;}return null;}
  clone(){const n=new Node(this.type);for(const k of Object.keys(this)){if(['parent','children','id'].includes(k))continue;n[k]=structuredClone(this[k]);}for(const c of this.children)n.appendChild(c.clone());this.parent.appendChild(n);return n;}
  remove(){this.parent.children.splice(this.parent.children.indexOf(this),1);this.removed=true;}
  async setReactionsAsync(r){this.reactions=r;}
}
function snapshot(n){const out={};for(const k of Object.keys(n)){if(k==='parent')continue;out[k]=k==='children'?n.children.map(snapshot):n[k];}return JSON.stringify(out);}
function setup({originals=true,font='Kantumruy Pro',fail=false}={}) {
  const root=new Node('DOCUMENT'),source=new Node('PAGE');root.appendChild(source);
  if(originals)for(let i=1;i<=6;i++){
    const n=new Node('FRAME');n.x=-506;n.y=1696+(i-1)*1120;n.resize(1440,1024);
    n.fills=[{type:'SOLID',color:{r:208/255,g:223/255,b:184/255}}];source.appendChild(n);
    if(i===1)n.id='3015:2';
    const t=new Node('TEXT');t.characters=({1:'FitMe: workouts that are right for you',3:'TARIFF SELECTION',6:'RESULTS OF THE TRAINING'})[i]||'INFORMATION';
    t.fontName={family:'Kantumruy Pro',style:'Medium'};t.resize(1240,80);t.x=100;t.y=137;n.appendChild(t);
  }
  const before=snapshot(source),messages=[];
  const figma={root,currentPage:source,mixed:Symbol(),ui:{postMessage:m=>messages.push(m)},
    showUI(){},notify(){},viewport:{scrollAndZoomIntoView(){}},
    async listAvailableFontsAsync(){return fail?[]:['Regular','Medium','SemiBold','Bold'].map(style=>({fontName:{family:font,style}}));},
    async loadFontAsync(){},async getNodeByIdAsync(id){return source.findOne(n=>n.id===id);},
    createFrame:()=>new Node('FRAME'),createText:()=>new Node('TEXT'),createRectangle:()=>new Node('RECTANGLE'),
    createNodeFromSvg(svg){assert.ok(svg.startsWith('<svg'));return new Node('SVG');},
    createPage(){const p=new Node('PAGE');root.appendChild(p);return p;},
    async setCurrentPageAsync(p){figma.currentPage=p;}
  };
  vm.runInNewContext(code,{figma,console});
  return {figma,root,source,before,messages};
}
test('creates 3 new screens, 3 corrected copies; never edits originals',async()=>{
 const a=setup();await a.figma.ui.onmessage({type:'build',originals:true});
 assert.equal(a.root.children.length,2);assert.equal(a.figma.currentPage.children.length,6);
 assert.equal(snapshot(a.source),a.before);assert.equal(a.messages.at(-1).done,true);
 const frames=a.figma.currentPage.children;
 for(const n of frames){assert.equal(n.width,1440);assert.equal(n.height,1024);}
 const s2=frames.find(n=>n.name==='02 / INFORMATION');
 assert.equal(s2.children.filter(n=>n.type==='FRAME'&&n.name==='next')[0].reactions[0].actions[0].destinationId,frames.find(n=>n.name.startsWith('03 /')).id);
 assert.equal(s2.layoutGrids[0].count,12);
 // Double-click or replay does not create a second page.
 await a.figma.ui.onmessage({type:'build',originals:true});assert.equal(a.root.children.length,2);
});
test('standalone mode creates only the requested missing screens',async()=>{
 const a=setup({originals:false});await a.figma.ui.onmessage({type:'build',originals:false});
 assert.equal(a.figma.currentPage.children.length,3);assert.equal(a.messages.at(-1).done,true);
});
test('missing sources produce a warning, not invented source screens',async()=>{
 const a=setup({originals:false});await a.figma.ui.onmessage({type:'build',originals:true});
 assert.equal(a.figma.currentPage.children.length,3);assert.match(a.messages.at(-1).text,/Не найден оригинал/);
});
test('font fallback is disclosed',async()=>{
 const a=setup({font:'Inter'});await a.figma.ui.onmessage({type:'build',originals:false});
 assert.match(a.messages.at(-1).text,/резервный шрифт Inter/);
});
test('font error leaves the file unchanged',async()=>{
 const a=setup({fail:true});await a.figma.ui.onmessage({type:'build',originals:true});
 assert.equal(a.root.children.length,1);assert.equal(snapshot(a.source),a.before);assert.equal(a.messages.at(-1).error,true);
});
