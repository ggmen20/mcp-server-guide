// Preview rasterizer. Uses @resvg/resvg-js and static preview font instances.
// Arena workspace cache paths can be overridden with RESVG_MODULE / FITME_PREVIEW_FONTS.
const fs=require('node:fs'),path=require('node:path');
const repo=path.resolve(__dirname,'../../..');
const modulePath=process.env.RESVG_MODULE||path.join(repo,'.cache/fitme-tools/node_modules/@resvg/resvg-js');
const fontDir=process.env.FITME_PREVIEW_FONTS||path.join(repo,'.cache/fitme-tools');
const {Resvg}=require(modulePath);
const weights=[400,500,600,700];
for(const number of [1,2,3,4,5,6]){
 const stem=path.join(__dirname,'screens',String(number).padStart(2,'0'));
 let svg=fs.readFileSync(stem+'.svg','utf8');
 svg=svg.replace(/font-family="Kantumruy Pro, Arial, sans-serif" font-size="([^"]+)" font-weight="(\d+)"/g,
  (_,size,weight)=>`font-family="FitMe Preview ${weight}" font-size="${size}" font-weight="${weight}"`);
 const renderer=new Resvg(svg,{font:{fontFiles:weights.map(w=>path.join(fontDir,`preview-${w}.ttf`)),loadSystemFonts:false}});
 fs.writeFileSync(stem+'.png',renderer.render().asPng());
}
console.log('Rendered all six wireframe previews.');
