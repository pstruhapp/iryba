import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const [port,out]=process.argv.slice(2); const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,geolocation:{latitude:49.95815,longitude:14.11664},permissions:["geolocation"]});
const pg=await ctx.newPage();
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L})); await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:${port}/#49.95815_14.11664`); await pg.waitForTimeout(2500); await pg.click("#reportBtn"); await pg.waitForTimeout(3000);
const h=await pg.evaluate(()=>{const e=document.getElementById("reportPanel"); return [e.getBoundingClientRect().top+scrollY, e.offsetHeight]});
await pg.setViewportSize({width:390,height:Math.ceil(h[1])+40}); await pg.evaluate(t=>scrollTo(0,t-20),h[0]); await pg.waitForTimeout(400); await pg.screenshot({path:out}); await b.close();
