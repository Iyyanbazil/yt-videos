const {chromium}=require('playwright')/* run from studio/ after: npm i --no-save three. About 0.3 s a frame; pipe frames to ffmpeg for a full clip */,fs=require('fs'),http=require('http');
(async()=>{const s=http.createServer((q,r)=>{if(q.url=='/'){r.setHeader('content-type','text/html');r.end(`<body style="margin:0"><script type="module">
import * as T from '/node_modules/three/build/three.module.js';
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920);R.shadowMap.enabled=true;document.body.append(R.domElement);
const S=new T.Scene();S.background=new T.Color(0x9fd3e6);const C=new T.PerspectiveCamera(40,1080/1920,.1,100);C.position.set(0,9,13);C.lookAt(0,0,0);
const L=new T.DirectionalLight(0xffffff,3);L.position.set(5,9,4);L.castShadow=true;S.add(L,new T.AmbientLight(0xffffff,1));
const g=new T.PlaneGeometry(14,14,160,160);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,2.4*Math.exp(-(x*x+z*z)/9)*(1+.3*Math.sin(x*3)*Math.cos(z*3))-.5)}g.computeVertexNormals();
const m=new T.Mesh(g,new T.MeshStandardMaterial({color:0x7fae55,flatShading:true}));m.castShadow=m.receiveShadow=true;S.add(m);const w=new T.Mesh(new T.PlaneGeometry(14,14).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:0x2f8fc0,transparent:true,opacity:.85}));w.receiveShadow=true;S.add(w);
window.f=t=>{m.rotation.y=t;R.render(S,C)};f(0);window.ok=1</script>`)}else{r.setHeader('content-type','text/javascript');r.end(fs.readFileSync('.'+q.url))}}).listen(8123);
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',m=>console.log(m.text()));await p.goto('http://localhost:8123/');await p.waitForFunction('window.ok');
const t=Date.now();for(let i=0;i<10;i++){await p.evaluate(i=>f(i/20),i);await p.screenshot({path:'three.jpg',type:'jpeg',quality:92})}console.log('ms/frame',(Date.now()-t)/10);await b.close();s.close()})()
