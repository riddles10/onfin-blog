const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [html,jobs]=process.argv.slice(2);const J=JSON.parse(fs.readFileSync(jobs));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);
for(const j of J){await p.evaluate(c=>window.setCard(c),j.p);await p.waitForTimeout(150);await p.screenshot({path:j.out});}
await b.close();})();
