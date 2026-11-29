// node stills.js comp.html out-dir t1,t2,...  -> one jpg per time
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [comp,out,ts]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('file://'+comp);await pg.evaluate(()=>window.__ready);
for(const t of ts.split(',')){await pg.evaluate(t=>__seek(t),parseFloat(t));await pg.screenshot({path:`${out}/t${t}.jpg`,type:'jpeg',quality:80})}
await b.close()})();
