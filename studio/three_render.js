// Reusable 3D renderer. Run from studio/:
//   node three_render.js scene.js still 1 5 9        -> scene_sheet frames in frames_still/
//   node three_render.js scene.js run DUR part parts -> frames/00001.jpg ... (start one process per part)
// scene.js is an ES module that defines window.f(t) (draws one frame on a 1080x1920 canvas) and sets window.ok=1.
const {chromium}=require('playwright'),fs=require('fs'),http=require('http');
(async()=>{const [,,scene,mode,...a]=process.argv;
const s=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/'){r.setHeader('content-type','text/html');r.end(`<body style="margin:0;background:#000"><script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js"}}</script><script type="module" src="/${scene}"></script>`)}
 else fs.readFile('.'+u,(e,d)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',u.endsWith('json')?'application/json':'text/javascript');r.end(d)})});
await new Promise(k=>s.listen(0,k));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>{if(!/GPU stall/.test(m.text()))console.log(m.text())});p.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await p.goto('http://localhost:'+s.address().port+'/');await p.waitForFunction('window.ok',null,{timeout:60000});
const shot=async(t,f)=>{await p.evaluate(t=>f(t),t);await p.screenshot({path:f,type:'jpeg',quality:94})};
if(mode=='still'){fs.rmSync('frames_still',{recursive:true,force:true});fs.mkdirSync('frames_still');for(let i=0;i<a.length;i++)await shot(+a[i],`frames_still/${String(i).padStart(3,'0')}.jpg`)}
else{fs.mkdirSync('frames',{recursive:true});const n=Math.round(+a[0]*30),k=+a[1]||0,m=+a[2]||1;for(let i=k;i<n;i+=m)await shot(i/30,`frames/${String(i).padStart(5,'0')}.jpg`)}
await b.close();s.close()})()
