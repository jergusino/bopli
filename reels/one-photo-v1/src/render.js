// node render.js comp.html outdir fps T workers -> outdir/f00000.jpg ...
const {chromium}=require('playwright');const fs=require('fs');
const [comp,out,fps,T,W]=process.argv.slice(2);const N=Math.round(parseFloat(T)*fps);fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const t0=Date.now();
 await Promise.all([...Array(+W).keys()].map(async w=>{
  const pg=await b.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));
  await pg.goto('file://'+comp);await pg.evaluate(()=>window.__ready);
  for(let i=w;i<N;i+=+W){const f=`${out}/f${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f))continue;
   await pg.evaluate(t=>__seek(t),i/fps);await pg.screenshot({path:f,type:'jpeg',quality:93})}
 }));console.log('frames',N,'sec',(Date.now()-t0)/1000);await b.close()})();
