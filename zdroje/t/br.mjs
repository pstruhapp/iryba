import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
import fs from "fs";
const [port,out,S]=process.argv.slice(2);
const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,geolocation:{latitude:50.2075,longitude:14.8039},permissions:["geolocation","clipboard-read","clipboard-write"]});
const pg=await ctx.newPage(); const errs=[]; pg.on("pageerror",e=>errs.push(e.message));
const L=`(()=>{const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:k==='getBounds'?()=>({pad:()=>P(),isValid:()=>true,extend:()=>P()}):P(),apply:()=>P()});window.L=P();})()`;
await pg.route(/leaflet.*\.js/,r=>r.fulfill({contentType:"application/javascript",body:L}));
await pg.route(/leaflet.*\.css|tile|basemaps|openstreetmap|goatcounter|gc\.zgo|open-meteo/,r=>r.fulfill({body:"{}"}));
await pg.goto(`http://localhost:${port}/#50.2075_14.8039`); await pg.waitForTimeout(2500);
const grab=async(sel,file)=>{ const d=await pg.evaluate(async s=>{const i=document.querySelector(s+" .brprev img"); if(!i) return null; const r=await fetch(i.src); const bl=await r.blob(); return await new Promise(res=>{const fr=new FileReader();fr.onload=()=>res(fr.result);fr.readAsDataURL(bl)});},sel); if(d) fs.writeFileSync(file,Buffer.from(d.split(",")[1],"base64")); return !!d; };
await pg.evaluate(()=>{ HTMLAnchorElement.prototype.click=function(){}; });
// úlovek
await pg.click("#catchBtn"); await pg.waitForTimeout(500); await pg.click("#cBragBtn"); await pg.waitForSelector("#smRows .smFish",{timeout:15000}); await pg.waitForTimeout(800);
await pg.selectOption("#smRows .smFish",{index:2}).catch(()=>{}); 
const fishOpt=await pg.evaluate(()=>{const s=document.querySelector("#smRows .smFish"); const i=[...s.options].findIndex(o=>/duhov|kapr obecn/i.test(o.textContent)); if(i>0) s.selectedIndex=i; return s.options[s.selectedIndex].textContent});
await pg.fill("#smRows .smLen","42"); await pg.setInputFiles('#smRows input[data-ph="0"]',S+"/t/ryba.jpg"); await pg.waitForTimeout(1500);
await pg.fill("#brSign","Pavel N."); await pg.check("#brRel"); await pg.click("#brCatch"); await pg.waitForTimeout(2500);
console.log("úlovek:",fishOpt, await grab("#brOut",out+"-ulovek.jpg"));
await pg.evaluate(()=>document.getElementById("brag").scrollIntoView({block:"start"})); await pg.waitForTimeout(300); await pg.screenshot({path:out+"-ulovek-form.png"});
// úklid
await pg.click("#cleanBtn"); await pg.waitForTimeout(2000);
await pg.evaluate(()=>document.getElementById("cleanBtn").scrollIntoView({block:"start"})); await pg.waitForTimeout(300); await pg.screenshot({path:out+"-uklid-form.png"});
await pg.setInputFiles("#clPhoto",S+"/t/uklid.jpg"); await pg.waitForTimeout(1200); await pg.fill("#clSign","Pavel N.");
await pg.click('#clBags [data-n="10"]'); await pg.click("#clSave"); await pg.waitForTimeout(1500); await pg.click("#clShare"); await pg.waitForTimeout(2500);
console.log("úklid:", await grab("#clOut",out+"-uklid.jpg"));
console.log("ERR",errs.filter(e=>!/primitive/.test(e))); await b.close();
