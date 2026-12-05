// Offline API behaviour tests, not a substitute for running in Figma.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const code=fs.readFileSync(path.join(__dirname,'../plugin/code.js'),'utf8');
class Node{
 constructor(type){this.type=type;this.name='';this.children=[];this.x=0;this.y=0;this.width=100;this.height=100;}
 appendChild(n){if(n.parent)n.parent.children.splice(n.parent.children.indexOf(n),1);this.children.push(n);n.parent=this;}
 resize(w,h){assert.ok(w>0&&h>0);this.width=w;this.height=h;}
 remove(){if(this.parent)this.parent.children.splice(this.parent.children.indexOf(this),1);this.removed=true;}
}
function snapshot(n){return JSON.stringify(n,(k,v)=>k==='parent'?undefined:v);}
function setup({family='Kantumruy Pro',missingFont=false,renderError=false}={}){
 const root=new Node('DOCUMENT'),original=new Node('PAGE');root.appendChild(original);original.name='Original page';
 const design=new Node('FRAME');design.name='Do not change original design';design.resize(1440,1024);original.appendChild(design);
 const before=snapshot(original),messages=[];
 const figma={currentPage:original,showUI(){},ui:{postMessage(m){messages.push(m);}},viewport:{scrollAndZoomIntoView(){}},
  async listAvailableFontsAsync(){return missingFont?[]:['Regular','Medium','SemiBold','Bold'].map(style=>({fontName:{family,style}}));},
  async loadFontAsync(){},createText:()=>new Node('TEXT'),createRectangle:()=>new Node('RECTANGLE'),createFrame:()=>new Node('FRAME'),
  createNodeFromSvg(svg){if(renderError)throw Error('Rendering failed');assert.ok(svg.startsWith('<svg'));assert.ok(!svg.includes('<text'));return new Node('SVG');},
  createPage(){const p=new Node('PAGE');root.appendChild(p);return p;},async setCurrentPageAsync(p){figma.currentPage=p;}};
 vm.runInNewContext(code,{figma});
 return {root,original,before,messages,figma};
}
function walk(n,fn){fn(n);for(const c of n.children)walk(c,fn);}
test('creates all six on a NEW page and never touches original design',async()=>{
 const a=setup();await a.figma.ui.onmessage({type:'build'});
 assert.equal(snapshot(a.original),a.before);assert.equal(a.root.children.length,2);
 const page=a.figma.currentPage;
 assert.equal(page.children.length,6);assert.equal(page.selection.length,6);
 assert.deepEqual(page.children.map(n=>n.name.slice(0,2)),['01','02','03','04','05','06']);
 for(const f of page.children){assert.equal(f.width,1440);assert.equal(f.height,1024);assert.equal(f.layoutGrids[0].count,12);}
 const six=page.children[5],slot=six.children.find(n=>n.name.includes('Footer placeholder'));
 assert.ok(slot);assert.equal(slot.y,839);assert.equal(slot.height,185);assert.equal(slot.children.length,0);
 assert.match(a.messages.at(-1).text,/6 макетов/);
});
test('headings, descriptions, figures and button labels are TEXT, not vector outlines',async()=>{
 const a=setup();await a.figma.ui.onmessage({type:'build'});
 const text=[];walk(a.figma.currentPage,n=>{if(n.type==='TEXT')text.push(n.characters);});
 for(const copy of ['TARIFF SELECTION','INFORMATION','ABOUT APP','TRAINING CATEGORIES','RESULTS OF THE TRAINING','Register','DOWNLOAD','Buy','12','Start small. Keep moving.'])assert.ok(text.includes(copy),copy);
 assert.ok(text.length>100);
});
test('fallback font is disclosed',async()=>{
 const a=setup({family:'Inter'});await a.figma.ui.onmessage({type:'build'});assert.match(a.messages.at(-1).text,/Резервный шрифт Inter/);
});
test('missing fonts leave originals and page count unchanged',async()=>{
 const a=setup({missingFont:true});await a.figma.ui.onmessage({type:'build'});
 assert.equal(a.root.children.length,1);assert.equal(snapshot(a.original),a.before);assert.equal(a.messages.at(-1).error,true);
});
test('render failure removes incomplete result page',async()=>{
 const a=setup({renderError:true});await a.figma.ui.onmessage({type:'build'});
 assert.equal(a.root.children.length,1);assert.equal(a.figma.currentPage,a.original);assert.equal(snapshot(a.original),a.before);assert.equal(a.messages.at(-1).error,true);
});
test('concurrent clicks do not create duplicate result pages',async()=>{
 const a=setup();await Promise.all([a.figma.ui.onmessage({type:'build'}),a.figma.ui.onmessage({type:'build'})]);assert.equal(a.root.children.length,2);
});
