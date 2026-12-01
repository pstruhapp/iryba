import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844}});
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:8768/#50.215_14.83`); await pg.waitForTimeout(2500);
await pg.evaluate(()=>[...document.querySelectorAll('button')].find(b=>/Najít 3 nejbližší/.test(b.textContent))?.click()); await pg.waitForTimeout(2500);
await pg.evaluate(()=>[...document.querySelectorAll('#out .card')].find(c=>c.textContent.includes('MLYNAŘICE 3'))?.click()); await pg.waitForTimeout(3000);
for (const [re,f] of [[/Poslední známé zarybnění/,'a'],[/Zarybnění místní|ZARYBNĚNÍ/,'b']]) { await pg.evaluate(src=>{const re=new RegExp(src,'i');const el=[...document.querySelectorAll('#detail .flownow, #detail .sec')].find(e=>re.test(e.innerText)); el?.scrollIntoView({block:'center'});},re.source); await pg.waitForTimeout(300); await pg.screenshot({path:process.argv[2]+f+'.png'}); }
await b.close();
