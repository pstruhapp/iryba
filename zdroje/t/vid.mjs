import { chromium } from "/home/claude/.npm-global/lib/node_modules/playwright/index.mjs";
const b=await chromium.launch(); const errs=[];
for (const [w,cs,tag] of [[390,"light","m"],[390,"dark","md"],[1200,"light","d"]]){
  const p=await b.newPage({viewport:{width:w,height:844},colorScheme:cs}); p.on("pageerror",e=>errs.push(e.message)); p.on("console",m=>{if(m.type()==="error")errs.push(m.text())});
  await p.route(/goatcounter|gc\.zgo|fonts\.g/,r=>r.fulfill({body:""}));
  await p.goto("http://localhost:8770/#video"); await p.waitForTimeout(600);
  await p.evaluate(()=>document.querySelector(".vhead").scrollIntoView()); await p.waitForTimeout(200); await p.screenshot({path:`v-home-${tag}.png`});
  await p.click(".vbtn"); await p.waitForLoadState(); await p.waitForTimeout(800); await p.screenshot({path:`v-page-${tag}.png`,fullPage:tag==="m"});
  await p.click("#t-k"); await p.waitForTimeout(300); console.log(tag, await p.$eval("#g-k",e=>e.hidden), await p.$eval("#g-p",e=>e.hidden), "sw", await p.evaluate(()=>document.documentElement.scrollWidth));
  const st=await p.evaluate(async()=>{const r=[];for(const v of document.querySelectorAll("video")){const a=await fetch(v.getAttribute("src"),{method:"HEAD"});const q=await fetch(v.getAttribute("poster"),{method:"HEAD"});if(!a.ok||!q.ok)r.push(v.getAttribute("src"))}return r});
  console.log("missing",st);
}
console.log("ERR",errs); await b.close();
