import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const [port,out]=process.argv.slice(2); const b=await chromium.launch();
for(const dark of [false,true]){ const pg=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:dark?"dark":"light"});
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L})); await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:${port}/#50.2_14.8`); await pg.waitForTimeout(2000);
await pg.evaluate(()=>document.getElementById("cleanBtn").scrollIntoView({block:"center"})); await pg.waitForTimeout(300);
const st=await pg.evaluate(()=>{const e=document.getElementById("cleanBtn"),c=getComputedStyle(e);return [c.color,c.backgroundColor,c.borderColor]});
console.log(dark?"tmavý":"světlý",st); await pg.screenshot({path:`${out}-${dark?"d":"l"}.png`}); await pg.close(); }
await b.close();
