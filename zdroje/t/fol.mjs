import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b=await chromium.launch();
for (const [p,n] of [[8768,'p'],[8769,'k']]) for (const dark of [false,true]) {
 const pg=await b.newPage({viewport:{width:390,height:844},colorScheme:dark?'dark':'light'});
 const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
 await pg.route(/open-meteo|unpkg|leaflet/,r=>r.abort());
 await pg.goto(`http://localhost:${p}/`,{waitUntil:'domcontentloaded'}); await pg.waitForTimeout(2500);
 const el=await pg.$('#follow'); await el.scrollIntoViewIfNeeded();
 const vis=await el.isVisible();
 await pg.screenshot({path:`/tmp/claude-0/-home-claude/89300597-16f0-528a-9cb8-ee3412aacd2e/scratchpad/t/fol-${n}${dark?'d':''}.png`});
 console.log(n,dark,vis,errs.slice(0,3));
 await pg.close();
}
await b.close();
