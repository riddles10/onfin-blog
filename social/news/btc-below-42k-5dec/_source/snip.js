const {chromium}=require('playwright');
(async()=>{const [url,needle,hl,out]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+(process.env.VW||900),height:1400},deviceScaleFactor:2});
await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(4000);
console.log('title',await p.title());await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){const cs=getComputedStyle(e);if(cs.position==='fixed'||cs.position==='sticky')e.remove();}document.body.style.overflow='auto';document.documentElement.style.overflow='auto';});
const loc=p.locator('p',{hasText:needle}).first();
console.log('count',await p.locator('p',{hasText:needle}).count());
await loc.evaluate((el,hl)=>{for(const h of JSON.parse(hl)){el.innerHTML=el.innerHTML.replace(h,'<mark style="background:#e6f99d;color:#000;padding:0 2px">'+h+'</mark>');}
el.style.fontSize='22px';el.style.lineHeight='1.5';el.style.padding='20px';el.style.background='#fff';el.style.color='#111';},hl);
await loc.scrollIntoViewIfNeeded();await loc.screenshot({path:out});await b.close();})();
