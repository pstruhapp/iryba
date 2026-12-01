import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:390,height:844}});
const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('http://localhost:8770/'); const el=await pg.$('#follow'); await el.scrollIntoViewIfNeeded();
await pg.screenshot({path:process.argv[2]}); console.log(errs); await b.close();
