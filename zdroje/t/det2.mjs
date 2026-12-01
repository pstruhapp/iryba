import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const [port,lat,lon,name,out]=process.argv.slice(2);
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844}});
const errs=[]; pg.on("pageerror",e=>errs.push(e.message)); pg.on("console",m=>{if(/zprRevir/.test(m.text()))errs.push(m.text())});
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo/,r=>r.fulfill({body:"{}"}));
await pg.route(/open-meteo/,r=>{const h=[],t=[],c=[],p=[],pr=[];const n=new Date();n.setMinutes(0,0,0);for(let i=-48;i<72;i++){const d=new Date(n.getTime()+i*36e5);h.push(new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,13)+":00");t.push(8);c.push(80);p.push(0);pr.push(1015)}
 const day=new Date(n-n.getTimezoneOffset()*6e4).toISOString().slice(0,10);
 r.fulfill({contentType:"application/json",body:JSON.stringify({hourly:{time:h,temperature_2m:t,cloud_cover:c,precipitation:p,pressure_msl:pr,surface_pressure:pr,wind_speed_10m:t},daily:{time:[day],sunrise:[day+"T06:40"],sunset:[day+"T16:30"]}})})});
await pg.goto(`http://localhost:${port}/#${lat}_${lon}`); await pg.waitForTimeout(2500);
await pg.evaluate(()=>[...document.querySelectorAll('button')].find(b=>/Najít 3 nejbližší/.test(b.textContent))?.click()); await pg.waitForTimeout(2500);
const ok=await pg.evaluate(n=>{const c=[...document.querySelectorAll('#out .card')].find(c=>c.textContent.toUpperCase().includes(n)); if(!c) return 'NENALEZENO'; c.click(); return 'ok'},name);
await pg.waitForTimeout(3500);
const t=await pg.evaluate(()=>document.getElementById('detail')?.innerText||'');
const pick=re=>t.split('\n').filter(l=>re.test(l)).slice(0,6).join(' || ');
console.log(ok,'\nHLAVA:',pick(/zarybnění|vysazen|Do vodní/i),'\nSANCE:',pick(/šance|Zarybnění|%/i));
await pg.screenshot({path:out,fullPage:true}); console.log('ERR',errs.filter(e=>!/primitive/.test(e))); await b.close();
