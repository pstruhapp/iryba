import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844}});
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto("http://localhost:8769/#50.2_14.8"); await pg.waitForTimeout(2500);
await pg.evaluate(()=>document.getElementById("flowBtn").scrollIntoView({block:"center"})); await pg.waitForTimeout(300); await pg.screenshot({path:process.argv[2]+"1.png"});
await pg.click("#flowBtn"); await pg.waitForTimeout(2500); await pg.screenshot({path:process.argv[2]+"2.png"}); await b.close();
