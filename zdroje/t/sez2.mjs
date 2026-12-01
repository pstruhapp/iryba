import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const [port,FD,lat,lon,name,out]=process.argv.slice(2);
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[]; pg.on("pageerror",e=>errs.push(e.message));
await pg.addInitScript(fd=>{const R=Date, T=new R(fd+"T10:00:00").getTime(), off=T-R.now(); class D extends R{constructor(...a){super(...(a.length?a:[R.now()+off]))} static now(){return R.now()+off}} window.Date=D;},FD);
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:${port}/#${lat}_${lon}`); await pg.waitForTimeout(2500);
const ban=await pg.evaluate(()=>{const e=document.getElementById('sezBanner'); return e&&!e.hidden?e.innerText:"(bez pruhu)"});
console.log("PRUH:",ban);
if(name){
 await pg.evaluate(()=>[...document.querySelectorAll('button')].find(b=>/Najít 3 nejbližší/.test(b.textContent))?.click()); await pg.waitForTimeout(2500);
 const cards=await pg.evaluate(()=>[...document.querySelectorAll('#out .card')].map(c=>c.innerText.replace(/\s+/g,' ').slice(0,70)));
 console.log("KARTY:",cards.join(" || "));
 await pg.evaluate(n=>{[...document.querySelectorAll('#out .card')].find(c=>c.textContent.toUpperCase().includes(n))?.click()},name);
 await pg.waitForTimeout(2500);
 const t=await pg.evaluate(()=>{const d=document.getElementById('detail'); if(!d) return ""; const a=[...d.querySelectorAll('.alert')].map(x=>"ALERT: "+x.innerText); const s=[...d.querySelectorAll('.st-h,.st-l')].map(x=>"STAV: "+x.parentElement.innerText); return a.concat(s).join("\n")});
 console.log(t.slice(0,900));
}
if(out) await pg.screenshot({path:out});
console.log("ERR",errs.filter(e=>!/primitive/.test(e))); await b.close();
