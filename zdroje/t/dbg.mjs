import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844}}); const errs=[]; pg.on("pageerror",e=>errs.push(e.message)); pg.on("console",m=>{if(m.type()==="error")errs.push(m.text())});
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto("http://localhost:8768/#50.2075_14.8039"); await pg.waitForTimeout(2500);
await pg.click("#catchBtn"); await pg.waitForTimeout(500); await pg.click("#cBragBtn"); await pg.waitForTimeout(4000);
console.log(await pg.evaluate(()=>({sendMe:document.getElementById("sendMe").hidden, rows:document.getElementById("smRows").children.length, html:document.getElementById("smRows").innerHTML.slice(0,200)})), errs);
await b.close();
