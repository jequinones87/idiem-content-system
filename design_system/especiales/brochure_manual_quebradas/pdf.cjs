const { chromium } = require('playwright');
(async()=>{const [,,src,out]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
// overflow check
const ov=await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>{const r=pg.getBoundingClientRect();let m=0;pg.querySelectorAll('.body *').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});return [r.bottom,m]}));
console.log('page bottom vs content bottom (px):',JSON.stringify(ov));
await p.pdf({path:out,printBackground:true,preferCSSPageSize:true});await b.close();})();
