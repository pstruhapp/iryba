import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const [port,out]=process.argv.slice(2);
const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:"dark",geolocation:{latitude:50.2075,longitude:14.8039},permissions:["geolocation"]});
const pg=await ctx.newPage(); const errs=[]; pg.on("pageerror",e=>errs.push(e.message));
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:${port}/#50.2075_14.8039`); await pg.waitForTimeout(2500);
await pg.click("#cleanBtn"); await pg.waitForTimeout(2000);
await pg.evaluate(()=>document.getElementById("cleanBtn").scrollIntoView({block:"start"})); await pg.screenshot({path:out+"-1.png"});
const opts=await pg.$$eval("#clRev option",o=>o.slice(0,3).map(x=>x.textContent)); console.log("revíry:",opts);
await pg.click('#clBags [data-n="20"]'); await pg.click("#clSave"); await pg.waitForTimeout(1500);
await pg.click('#clBags [data-n="10"]'); await pg.click("#clSave"); await pg.waitForTimeout(1500);
console.log("OUT:",await pg.$eval("#clOut",e=>e.innerText.replace(/\n/g," | ")));
console.log("STATS:",await pg.$eval("#clStats",e=>e.innerText.replace(/\n+/g," | ").slice(0,300)));
await pg.evaluate(()=>document.getElementById("cleanPanel").scrollIntoView({block:"start"})); await pg.waitForTimeout(300); await pg.screenshot({path:out+"-2.png",fullPage:false});
// share image render test
const img=await pg.evaluate(async()=>{ let got=null; const oc=HTMLAnchorElement.prototype.click; HTMLAnchorElement.prototype.click=function(){got=this.href}; document.getElementById("clShare").click(); await new Promise(r=>setTimeout(r,1500)); HTMLAnchorElement.prototype.click=oc; if(!got) return null; const r=await fetch(got); const bl=await r.blob(); return await new Promise(res=>{const fr=new FileReader();fr.onload=()=>res(fr.result);fr.readAsDataURL(bl)}); });
if(img){ const fs=await import("fs"); fs.writeFileSync(out+"-share.png",Buffer.from(img.split(",")[1],"base64")); }
console.log("ERR",errs.filter(e=>!/primitive/.test(e))); await b.close();
