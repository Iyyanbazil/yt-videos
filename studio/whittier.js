// Whittier, Alaska: one unbroken camera journey through a 3D snow diorama. x = east, z = south, y = up.
import * as T from 'three';
const J=await (await fetch('/whittier.json')).json(),L=J.map(r=>r.t),E=J.map(r=>r.e);
const cw=(i,s)=>J[i].cap.find(c=>c[1].includes(s))[0];
await Promise.all(['60px "Archivo Black"','700 60px Poppins','60px Anton'].map(f=>document.fonts.load(f)));
const W=1080,H=1920,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u,back=x=>{x=cl(x);return 1+2.4*(x-1)**3+1.4*(x-1)**2};
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647},ru=(a,b)=>a+(b-a)*rnd();
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);const g=cv.getContext('2d');
const S=new T.Scene(),C=new T.PerspectiveCamera(40,W/H,.1,400);S.fog=new T.Fog(0xffffff,130,330);
const sun=new T.DirectionalLight(0xffffff,2.4);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-26,right:26,top:26,bottom:-26,near:1,far:140});sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;
const hemi=new T.HemisphereLight(0xffffff,0x8899bb,1.4);S.add(sun,sun.target,hemi);
const M=(c,o={})=>new T.MeshLambertMaterial({color:c,...o});
const box=(p,w,h,d,x,y,z,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m.isMaterial?m:M(m));q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
const cyl=(p,r1,r2,h,x,y,z,m,n=10)=>{const q=new T.Mesh(new T.CylinderGeometry(r1,r2,h,n),m.isMaterial?m:M(m));q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
// ---- terrain
const noise=(x,z)=>Math.sin(x*.31+1.3*Math.sin(z*.17))*Math.cos(z*.27+Math.sin(x*.13))+.5*Math.sin(x*.77+z*.53)+.35*Math.cos(z*.91-x*.6);
const XW=-46,XE=-8;
function hgt(x,z){
  const r=ss((x-XW+1)/17)*ss((XE+1-x)/15),n=noise(x,z);let h=r*(23+4*Math.sin(z*.12+.6)+3*n);
  const so=ss((z-17.5)/17)*ss((x-XE+14)/12);h=Math.max(h,so*(24+5*Math.sin(x*.16)+3*n));
  const no=ss((-z-58)/22);h=Math.max(h,no*(26+6*Math.sin(x*.11)+3*n));
  const w=ss((XW-22-x)/20);h=Math.max(h,w*(20+3*n));
  if(x>XE-4&&h<.6)h=mix(h,-2.4,ss((-z-7.2)/3)*ss((x-XE+4)/4)*(1-no));
  return h}
{const geo=new T.PlaneGeometry(210,170,150,122);geo.rotateX(-Math.PI/2);const p=geo.attributes.position;
 for(let i=0;i<p.count;i++){let x=p.getX(i),z=p.getZ(i);x+=ru(-.4,.4);z+=ru(-.4,.4);x-=10;p.setXYZ(i,x,hgt(x,z)-.02,z)}
 const q=geo.toNonIndexed();q.computeVertexNormals();const P=q.attributes.position,N=q.attributes.normal,col=new Float32Array(P.count*3),c=new T.Color();
 for(let i=0;i<P.count;i+=3){const y=(P.getY(i)+P.getY(i+1)+P.getY(i+2))/3,ny=N.getY(i);c.set(ny<.3&&y>4?0x7f87a8:ny<.46&&y>3?0xc3cae4:0xf4f6ff);const k=ru(.96,1.03);for(let j=0;j<3;j++)col.set([c.r*k,c.g*k,c.b*k],(i+j)*3)}
 q.setAttribute('color',new T.BufferAttribute(col,3));
 const m=new T.MeshLambertMaterial({vertexColors:true,flatShading:true,side:T.DoubleSide});
 m.onBeforeCompile=s=>{s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvW=position;');
  s.fragmentShader='varying vec3 vW;\n'+s.fragmentShader.replace('void main() {',`void main() {
   if(vW.x>${(XW-2).toFixed(1)}&&vW.x<${(XE+2).toFixed(1)}&&abs(vW.z)<1.6&&vW.y<2.9-.5*abs(vW.z))discard;
   if(vW.x>2.2&&vW.x<7.9&&vW.z>7.7&&vW.z<13.1&&vW.y<1.)discard;`)};
 const t=new T.Mesh(q,m);t.receiveShadow=true;t.castShadow=true;S.add(t)}
const sea=new T.Mesh(new T.PlaneGeometry(200,90).rotateX(-Math.PI/2),M(0x3f7fa8));sea.position.set(60,-.7,-48);sea.receiveShadow=true;S.add(sea);
// spruces
{const spots=[];let tries=0;while(spots.length<620&&tries++<9000){const x=ru(-80,70),z=ru(-45,46),h=hgt(x,z);if(h<-.1||h>13)continue;if(x>XE-1&&x<46&&z>-9&&z<17.8)continue;if(Math.abs(z)<4&&(x<XW+6||x>XE-6))continue;if(x<XW+4&&z<1&&z>-16)continue;if(x>XE-14&&x<XE+1&&z>5&&z<17)continue;spots.push([x,h,z,ru(.7,1.5)])}
 const o=new T.Object3D();[[.9,1.7,1.0,0x2f5d5a],[.68,1.4,1.9,0x3a6f68],[.42,1.1,2.7,0xe9eefc]].forEach(([r,h,y,c])=>{const m=new T.InstancedMesh(new T.ConeGeometry(r,h,7),new T.MeshLambertMaterial({color:c,flatShading:true}),spots.length);spots.forEach(([x,hh,z,s],i)=>{o.position.set(x,hh+y*s-.2,z);o.scale.setScalar(s);o.rotation.y=i;o.updateMatrix();m.setMatrixAt(i,o.matrix)});m.castShadow=true;S.add(m)})}
// ---- road, rails, tunnel
const ASPH=M(0x4a4f63),RAIL=M(0xc9cede),STONE=M(0x8b90a8,{flatShading:true}),WARM=new T.MeshBasicMaterial({color:0xffd889});
box(S,66,.12,2.2,-57-10,.0,0,ASPH);box(S,XE-XW+4,.12,3,(XE+XW)/2,.0,0,ASPH);box(S,34,.12,2.2,XE+16,.0,0,ASPH);
for(const z of[-.42,.42])box(S,130,.06,.07,-35,.08,z,RAIL);
{const sh=new T.Shape();sh.moveTo(-1.25,0);sh.lineTo(-1.25,1.5);sh.quadraticCurveTo(-1.2,2.5,0,2.55);sh.quadraticCurveTo(1.2,2.5,1.25,1.5);sh.lineTo(1.25,0);
 const pts=sh.getPoints(10),n=40,x0=XW-1,x1=XE+1,v=[],col=[],c=new T.Color();for(let i=0;i<n;i++)for(let k=0;k<pts.length-1;k++){const a=x0+(x1-x0)*i/n,b=x0+(x1-x0)*(i+1)/n,p=pts[k],q=pts[k+1];v.push(a,p.y,p.x,b,p.y,p.x,b,q.y,q.x,a,p.y,p.x,b,q.y,q.x,a,q.y,q.x);c.set(0x77708a).multiplyScalar(ru(.8,1.1));for(let j=0;j<6;j++)col.push(c.r,c.g,c.b)}
 const b=new T.BufferGeometry();b.setAttribute('position',new T.Float32BufferAttribute(v,3));b.setAttribute('color',new T.Float32BufferAttribute(col,3));S.add(new T.Mesh(b,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})));
 for(let i=0;i<12;i++){const x=x0+2+i*(x1-x0-4)/11;box(S,1.1,.06,.16,x,2.42,0,WARM).castShadow=false}}
function portal(x,dir){const G=new T.Group();G.position.x=x;S.add(G);
 for(const z of[-1.75,1.75])box(G,1.6,2.9,1,0,1.45,z,STONE);box(G,1.6,.9,4.5,0,3.1,0,STONE);
 const sh=new T.Shape();sh.moveTo(-3.1,0);sh.lineTo(0,2.3);sh.lineTo(3.1,0);const e=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:2.4,bevelEnabled:false}),M(0xf4f6ff));e.rotation.y=Math.PI/2;e.position.set(-1.2,3.5,0);e.castShadow=true;G.add(e);
 const f=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:.2,bevelEnabled:false}),M(0xd9534f));f.rotation.y=Math.PI/2;f.scale.set(.86,.8,1);f.position.set(dir>0?1.22:-1.42,3.5,0);G.add(f);
 const gate=new T.Group();G.add(gate);for(let k=0;k<6;k++)box(gate,.12,.36,2.5,dir*.86,.2+k*.4,0,M(k%2?0xf5c542:0x2b2f45));
 const lamps=[-1,1].map(s=>{const q=new T.Mesh(new T.SphereGeometry(.2,12,10),new T.MeshBasicMaterial({color:0x33ff88}));q.position.set(dir*.95,2.95,s*1.6);G.add(q);return q});return{gate,lamps}}
const PW=portal(XW-.4,-1),PE=portal(XE+.4,1);
const setGate=(p,open,red)=>{p.gate.position.y=2.55*open;p.gate.visible=open<.98;p.lamps.forEach(l=>l.material.color.set(red?0xff3b3b:0x37e58a))};
// ---- vehicles
function car(c){const G=new T.Group();box(G,1.5,.36,.78,0,.42,0,c);box(G,.85,.34,.7,-.08,.76,0,M(0x2c3550));box(G,.8,.07,.72,-.08,.95,0,c);for(const x of[-.45,.45])for(const z of[-.36,.36]){const w=cyl(G,.19,.19,.14,x,.22,z,0x1c2030,12);w.rotation.x=Math.PI/2}
 for(const z of[-.26,.26]){box(G,.05,.13,.17,.76,.46,z,new T.MeshBasicMaterial({color:0xfff2b8}));box(G,.05,.12,.17,-.76,.46,z,new T.MeshBasicMaterial({color:0xff4b4b}))}S.add(G);return G}
const hero=car(0xffb52e),car2=car(0x4c8dff),car3=car(0xf2f2f7);
const train=new T.Group();S.add(train);{box(train,3.4,1.25,1.25,0,.95,0,0x1f4fa8);box(train,1.1,.55,1.2,-1.1,1.75,0,0xf5c542);box(train,3.42,.22,1.28,0,.8,0,0xf5c542);box(train,.05,.3,.9,-1.67,1.8,0,0x222a44);box(train,.06,.2,.26,-1.72,1.2,0,new T.MeshBasicMaterial({color:0xfff2b8}));
 for(let k=1;k<4;k++){box(train,3.5,1.45,1.2,3.75*k,1.05,0,k%2?0xf5c542:0x1f4fa8);box(train,2.9,.4,1.23,3.75*k,1.3,0,0x26304f)}for(let k=0;k<4;k++)box(train,3,.25,.9,3.75*k,.22,0,0x23283c)}
// ---- town: one big building with a removable front
const BX=16,FL=12/14,F0=4.2,CREAM=0xf3d9b8,winMat=new T.MeshBasicMaterial({color:0x35456e}),litMat=new T.MeshBasicMaterial({color:0xffd46b});
const B=new T.Group();S.add(B);const RW=5,RH=4*FL,rx0=BX-RW,rx1=BX+RW;
const SEC=[0xf0c9a2,0xf6e3c5,0xe9a88b];
box(B,6,12,3.6,8,6,6,SEC[2]);box(B,6,12,3.6,24,6,6,SEC[0]);box(B,10,12-2*RH,3.6,BX,(12+2*RH)/2,6,SEC[1]);box(B,10,2*RH,.6,BX,RH,7.5,SEC[1]);
box(B,22.4,.3,4,BX,12.12,6,0xffffff);for(const x of[8,24])box(B,2.6,1,2,x,12.7,6,0x9aa3c0);box(B,1.6,.5,1.4,BX-2,12.5,6,0x9aa3c0);
const wins=[];function win(p,x,y,z,ry=0){const lit=rnd()<.45;const q=new T.Mesh(new T.PlaneGeometry(.62,.46),(lit?litMat:winMat));q.position.set(x,y,z);q.rotation.y=Math.PI+ry;p.add(q);wins.push(q)}
for(let f=0;f<14;f++){for(let k=0;k<22;k++){const x=5.5+k;if(f<8&&x>rx0&&x<rx1)continue;win(B,x,(f+.55)*FL,F0-.02)}for(const z of[5,6,7]){win(B,4.98,(f+.55)*FL,z,Math.PI/2);}}
for(let f=0;f<14;f++)for(let k=0;k<22;k++){const q=new T.Mesh(new T.PlaneGeometry(.62,.46),rnd()<.4?litMat:winMat);q.position.set(5.5+k,(f+.55)*FL,7.83);B.add(q)}
// people
function person(shirt,skin,hair,o={}){const G=new T.Group(),k=o.k||1;const b=new T.Mesh(new T.CapsuleGeometry(.24,.34,4,10),M(shirt));b.position.y=.62;b.castShadow=true;G.add(b);const h=new T.Mesh(new T.SphereGeometry(.25,16,12),M(skin));h.position.y=1.2;h.castShadow=true;G.add(h);
 const hr=new T.Mesh(new T.SphereGeometry(.27,16,10,0,7,0,1.45),M(hair));hr.position.set(0,1.23,-.02);hr.rotation.x=-.3;G.add(hr);for(const x of[-.09,.09]){const e=new T.Mesh(new T.SphereGeometry(.035,8,6),new T.MeshBasicMaterial({color:0x222233}));e.position.set(x,1.2,.235);G.add(e)}
 G.legs=[-.11,.11].map(x=>{const l=new T.Group();l.position.set(x,.36,0);box(l,.15,.36,.17,0,-.18,0,o.pants||0x3b4468);G.add(l);return l});G.arms=[-.28,.28].map(x=>{const l=new T.Group();l.position.set(x,.82,0);box(l,.11,.4,.12,0,-.18,0,shirt);G.add(l);return l});
 if(o.bag)box(G,.34,.4,.2,0,.68,-.27,o.bag);G.scale.setScalar(k);return G}
const walk=(p,t,a=1)=>{const s=Math.sin(t*11)*.6*a;p.legs[0].rotation.x=s;p.legs[1].rotation.x=-s;p.arms[0].rotation.x=-s;p.arms[1].rotation.x=s;p.position.y=(p.by||0)+Math.abs(Math.sin(t*11))*.05*a};
// rooms: on screen left is east (+x) because the camera looks south
const rooms=[];function room(ix,iy,wall,floor,fill){const G=new T.Group(),x=ix?BX-RW/2:BX+RW/2;G.position.set(x,iy*RH,F0);G.rotation.y=Math.PI;/* local +x = screen right, +z toward camera */B.add(G);
 const lm=c=>new T.MeshLambertMaterial({color:c,emissive:c,emissiveIntensity:.34});
 box(G,RW,RH,.1,0,RH/2,-2.95,lm(wall));box(G,RW,.14,3,0,.07,-1.5,lm(floor));box(G,RW,.1,3,0,RH-.05,-1.5,lm(0xffffff));for(const s of[-1,1])box(G,.12,RH,3,s*(RW/2-.06),RH/2,-1.5,lm(wall)).castShadow=false;
 box(G,1.6,.07,.5,0,RH-.13,-1.3,WARM).castShadow=false;fill(G,lm);
 const P=new T.Group();P.position.set(x,iy*RH+RH/2,F0-.05);B.add(P);const w=box(P,RW,RH,.12,0,0,.06,M(SEC[1]));for(let f=0;f<4;f++)for(let k=0;k<5;k++)win(P,k-2,(f+.55)*FL-RH/2,-.02);rooms.push({G,P,x,y:iy*RH+RH/2});return rooms.at(-1)}
const post=room(0,1,0x9cc4ec,0x5d6f9c,(G,m)=>{for(let i=0;i<6;i++)for(let k=0;k<4;k++){box(G,.42,.36,.2,-1.9+i*.46,1.35+k*.4,-2.75,m((i*3+k)%5?0xdfe8f7:0xe0564f))}box(G,2.7,.95,.55,-.6,.6,-1.1,m(0x2f58a8));box(G,2.8,.1,.7,-.6,1.1,-1.1,m(0xffffff));box(G,.7,.4,.45,-1.5,1.35,-1.1,m(0xc99a63));box(G,.5,.3,.4,-1.45,1.7,-1.1,m(0xb98650));box(G,.75,1.1,.6,1.75,.7,-1.5,m(0x2456b8));const p=person(0x2f58a8,0xe8b58f,0x40302a);p.position.set(-.5,.14,-1.7);G.add(p);G.p=p;const e=new T.Group();box(e,1.0,.66,.06,0,0,0,m(0xffffff));const s=new T.Mesh(new T.CircleGeometry(.1,14),m(0xe0564f));s.position.set(.32,.17,.04);e.add(s);for(const a of[-1,1]){const q=box(e,.56,.05,.02,a*.23,.02,.045,m(0x9aa7c9));q.rotation.z=a*.55}e.position.set(1,2.3,-.7);G.add(e);G.e=e});
const shop=room(1,1,0xffe19a,0xb9764a,(G,m)=>{const c=[0xe0564f,0x4caf7a,0x4c8dff,0xf59f3a,0xffffff,0x9b6bd6];for(let y=0;y<3;y++){box(G,4.4,.08,.55,0,.75+y*.72,-2.6,m(0x8c5a38));for(let i=0;i<12;i++){const h=.28+((i*7+y*5)%4)*.07;i%3==1?cyl(G,.12,.12,h,-1.98+i*.36,.8+y*.72+h/2,-2.55,m(c[(i+y)%6])):box(G,.27,h,.3,-1.98+i*.36,.8+y*.72+h/2,-2.55,m(c[(i*5+y)%6]))}}
 box(G,1.7,.4,.8,-1.35,.35,-1,m(0x8c5a38));for(let i=0;i<14;i++){const q=new T.Mesh(new T.SphereGeometry(.16,10,8),m(i%2?0xf08a24:0xd8433b));q.position.set(-2+(i%5)*.32,.66+(i>9?.14:0),-.85-(i%3)*.2);G.add(q)}const p=person(0x4caf7a,0x8d5a3c,0x1d1a1c);p.position.set(.8,.14,-1.2);G.add(p);G.p=p;const b=box(G,.45,.5,.3,1.5,.4,-1,m(0xd9a566))});
const wash=room(1,0,0xb8ecdf,0x4b8f8a,(G,m)=>{G.d=[];for(let i=0;i<4;i++)for(let y=0;y<2;y++){const x=-1.75+i*1.0;box(G,.92,1.1,.8,x,.7+y*1.14,-2.45,m(0xffffff));const r=new T.Mesh(new T.TorusGeometry(.29,.06,8,20),m(0x8fa3bf));r.position.set(x,.68+y*1.14,-2.03);G.add(r);const d=new T.Group();d.position.set(x,.68+y*1.14,-2.04);const w=new T.Mesh(new T.CircleGeometry(.28,20),m(0x4aa3df));d.add(w);const cc=[0xe0564f,0xf5c542,0xffffff,0x9b6bd6];for(let k=0;k<3;k++){const q=new T.Mesh(new T.CircleGeometry(.1,8),m(cc[(i+k+y)%4]));q.position.set(.14*Math.cos(k*2.1),.14*Math.sin(k*2.1),.01);d.add(q)}G.add(d);G.d.push(d)}
 const p=person(0x9b6bd6,0xf0c6a2,0xc9763a);p.position.set(1.5,.14,-1);p.rotation.y=-.4;G.add(p);G.p=p;box(G,.7,.4,.5,.6,.34,-1,m(0xf59f3a));box(G,.5,.16,.4,.6,.6,-1,m(0xffffff))});
const chur=room(0,0,0xe7d3f2,0x7d5a8c,(G,m)=>{const c=[0xe0564f,0xf5c542,0x4c8dff,0x4caf7a,0x9b6bd6];const w=new T.Shape();w.moveTo(-.6,0);w.lineTo(-.6,1.2);w.quadraticCurveTo(-.5,1.9,0,2.1);w.quadraticCurveTo(.5,1.9,.6,1.2);w.lineTo(.6,0);
 for(const x of[-1.65,1.65]){const q=new T.Mesh(new T.ShapeGeometry(w),m(0xffffff));q.scale.set(.82,.82,1);q.position.set(x,1.05,-2.88);G.add(q);for(let k=0;k<10;k++)box(G,.36,.22,.03,x-.2+(k%2)*.4,1.22+(k>>1)*.27,-2.86,m(c[(k*3)%5]))}
 box(G,.16,1.5,.1,0,2.15,-2.85,m(0x8c5a38));box(G,.85,.16,.1,0,2.4,-2.85,m(0x8c5a38));for(let r=0;r<2;r++)for(const s of[-1,1]){box(G,1.8,.14,.42,s*1.2,.5,-1.75+r*.95,m(0xa8703f));box(G,1.8,.6,.1,s*1.2,.75,-1.5+r*.95,m(0xa8703f))}
 [[-1.6,0xe0564f,0x40302a],[-.8,0x4c8dff,0xdddddd],[1.1,0xf5c542,0x40302a]].forEach(([x,s,h])=>{const p=person(s,0xe8b58f,h);p.position.set(x,.3,-1.75);p.rotation.y=Math.PI;G.add(p)});const p=person(0x3a3550,0xc98f69,0x40302a);p.position.set(0,.2,-2.4);G.add(p);G.p=p});
// ---- school, underground walkway, harbor
const SC=new T.Group();S.add(SC);box(SC,10,2,3,9.2,1,14.6,0xe0705a);box(SC,10.4,.3,3.4,9.2,2.1,14.6,0xffffff);for(let i=0;i<5;i++)for(const y of[1])box(SC,.06,.7,.0+.4,4.18,y,13.6+i*.5,litMat);for(let i=0;i<8;i++)box(SC,.8,.8,.05,5.4+i*1.15,1.1,13.08,litMat);cyl(SC,.05,.05,3.6,5,3.6,15,0xd5dbea);const flagp=box(SC,.05,.7,1.2,5,5,15.65,0x4c8dff);
const TX=6.5;{const U=c=>new T.MeshLambertMaterial({color:c,emissive:c,emissiveIntensity:.45});box(S,2.8,.1,5.4,TX,-1.95,10.4,U(0xd9825b));box(S,.1,2,5.4,TX+1.35,-1,10.4,U(0xffe9c4));{const e=M(0x8a6a58),d=M(0x6f5548);box(S,2.95,.6,5.4,3.67,-2.2,10.4,e);for(const z of[7.72,13.08]){box(S,2.95,2,.1,3.67,-1,z,d);box(S,2.95,.4,.12,3.67,-.2,z,0xf4f6ff)}}for(const z of[7.72,13.08]){box(S,2.8,2,.1,TX,-1,z,U(0xf6cf95));box(S,1,1.5,.14,TX,-1.2,z+(z<9?.03:-.03),U(z<9?0x7a4a35:0x3f7fd0))}for(let i=0;i<6;i++)box(S,.05,.4,.55,TX+1.28,-.8,8.4+i*.82,U([0xe0564f,0xf5c542,0x4c8dff,0x4caf7a,0x9b6bd6,0xf59f3a][i]))}
const lid=box(S,5.7,.5,5.35,5.05,-.24,10.4,M(0xf7f9ff));
const kids=[[0xe0564f,0xe8b58f,0x40302a,0x4c8dff],[0x4caf7a,0x8d5a3c,0x1d1a1c,0xf5c542],[0x4c8dff,0xf0c6a2,0xc9763a,0xe0564f],[0xf5c542,0xe8b58f,0x2a2422,0x9b6bd6],[0x9b6bd6,0xc98f69,0x40302a,0x4caf7a]].map(([a,b,c,d])=>{const p=person(a,b,c,{bag:d,k:.95});S.add(p);p.by=-1.9;return p});
const boats=[[2,-15,0xe0564f],[8,-13,0x4c8dff],[27,-14,0xf5c542],[33,-12,0x4caf7a],[-1,-20,0xffffff]].map(([x,z,c],i)=>{const G=new T.Group();box(G,3,.6,1.1,0,.1,0,c);box(G,1.2,.7,.8,-.3,.7,0,0xffffff);cyl(G,.04,.04,2,.6,1.3,0,0x555c77);G.position.set(x,-.6,z);G.rotation.y=.3*i;S.add(G);return G});
for(const [x,z,w,c]of[[33,1,4,0xb7584c],[38,5,3.4,0x6f86b8]]){box(S,w,1.7,2.6,x,.85,z,c);box(S,w+.4,.25,3,x,1.8,z,0xffffff)}for(let i=0;i<4;i++)box(S,.8,.12,7,i*9+1,-.35,-9.5,0x8c6a4a);
// snow column ruler, 20 feet = 1.52 units, drawn 3x taller for the diorama
const RX=1.2,RZ=.5-3.2,RHT=5.6,ruler=new T.Group();S.add(ruler);ruler.position.set(RX,0,RZ);box(ruler,2.3,.2,2.3,0,.1,0,0x2b2f45);const glass=box(ruler,2,RHT,2,0,.2+RHT/2,0,new T.MeshLambertMaterial({color:0xbfe3ff,transparent:true,opacity:.22,depthWrite:false}));glass.castShadow=false;const fill=box(ruler,1.9,1,1.9,0,.5,0,new T.MeshLambertMaterial({color:0xffffff,emissive:0xffffff,emissiveIntensity:.5}));for(let k=1;k<=4;k++)box(ruler,.5,.09,.09,-.8,.2+RHT*k/4.0,-1.05,0xe0564f);
// falling snow
const NS=2600,sn=new Float32Array(NS*3),sb=[...Array(NS)].map(()=>[rnd(),rnd(),rnd(),ru(.7,1.4)]);const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(sn,3));
const dot=document.createElement('canvas');dot.width=dot.height=32;{const q=dot.getContext('2d'),r=q.createRadialGradient(16,16,2,16,16,15);r.addColorStop(0,'#fff');r.addColorStop(1,'#fff0');q.fillStyle=r;q.fillRect(0,0,32,32)}
const snow=new T.Points(sg,new T.PointsMaterial({size:.22,map:new T.CanvasTexture(dot),transparent:true,depthWrite:false,color:0xffffff}));snow.frustumCulled=false;S.add(snow);
const guy=person(0xffb52e,0xe8b58f,0x40302a);guy.scale.setScalar(1.05);B.add(guy);
// ---- time of day: [t, top, horizon, sun, sunI, hemiI, night]
const n1=L[3],n2=E[3],nz=L[10];
const TOD=[[0,'#ff9fb0','#ffe1c4','#ffd2a0',2.5,1.35,.25],[2.4,'#ff9fb0','#ffe1c4','#ffd2a0',2.5,1.35,.25],[4.8,'#6fb7ee','#dff1ff','#fff3dc',2.6,1.5,0],[L[2]+2.2,'#6fb7ee','#dff1ff','#fff3dc',2.6,1.5,0],[n1-.2,'#6a4fa0','#ff9a76','#ff9a66',1.8,1.0,.5],[n1+.8,'#141a44','#3a4a8c','#8fa8ff',1.1,1.2,1],[n2-.6,'#141a44','#3a4a8c','#8fa8ff',1.1,1.2,1],[n2+.35,'#ff9d8a','#ffe0b8','#ffcf96',2.4,1.3,.3],[L[4]+1.4,'#5fb0f0','#e6f4ff','#fff1d6',2.6,1.5,0],[E[6],'#5fb0f0','#e6f4ff','#fff1d6',2.5,1.5,0],[L[8]-.1,'#8fb4d8','#dbe8f5','#eef3ff',2.0,1.5,.1],[L[8]+.7,'#8296b8','#c3d0e2','#dfe8ff',1.5,1.4,.35],[E[8],'#8296b8','#c3d0e2','#dfe8ff',1.5,1.4,.35],[L[9]+1.2,'#c98bd0','#ffd0b0','#ffc090',2.2,1.35,.4],[nz-.7,'#7a5fc0','#ff9f86','#ff9a70',1.7,1.1,.7],[nz+.4,'#171d4c','#4353a0','#93a9ff',1.2,1.35,1],[99,'#171d4c','#4353a0','#93a9ff',1.2,1.35,1]].map(k=>[k[0],new T.Color(k[1]),new T.Color(k[2]),new T.Color(k[3]),k[4],k[5],k[6]]);
const lerpKey=(K,t)=>{let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;return[K[i],K[i+1],ss((t-K[i][0])/(K[i+1][0]-K[i][0]))]};
// ---- camera, one continuous move
const c6=['post','grocery','laundromat','church'].map(s=>cw(6,s)),DR=[post,shop,wash,chur],rv=(r,d)=>[r.x,r.y+.1,F0-d];
const tun0=n2+.05,tun1=L[4]+1.0;
const CK=[[0,[24,2.6,-15],[16.5,6.4,6]],[2.45,[20,10,-43],[15,6.5,6]],[3.6,[-26,84,-62],[-26.5,2,0]],[4.4,[-29,82,-62],[-27.5,2,0]],[L[2]+.3,[-68,7,-12],[-47,4,0]],[L[2]+2.4,[-62,4.2,-7.5],[-46,2.6,0]],[n1+.4,[-57.5,3.4,-6],[-46.5,2.5,0]],[n2-.35,[-56,3.2,-4.6],[-46.5,2.4,0]],[tun0,[-53,2.1,-.6],[-44,1.6,0]],[tun0+.35,[-48,1.75,0],[-38,1.4,0]],[tun1-.3,[-14,1.75,0],[-2,1.7,0]],[tun1+.1,[-5,2.2,-.6],[8,3.4,1.5]],[cw(4,'Whittier')+.7,[4,9,-24],[14,5.5,5]],[E[4],[9,13,-45],[14.5,6.5,5]],
 [L[5]+1.2,[15,12,-47],[15.6,6.5,6]],[E[5]-.1,[21,9,-38],[16,6.4,6]],[c6[0]+.05,rv(post,16.5),[post.x,post.y+.1,6]],[c6[0]+.55,rv(post,15.6),[post.x,post.y+.1,6]],[c6[1]+.15,rv(shop,15.8),[shop.x,shop.y+.1,6]],[c6[1]+.85,rv(shop,15.4),[shop.x,shop.y+.1,6]],[c6[2]+.12,rv(wash,15.8),[wash.x,wash.y+.3,6]],[c6[2]+.5,rv(wash,15.4),[wash.x,wash.y+.3,6]],[c6[3]+.15,rv(chur,15.8),[chur.x,chur.y+.3,6]],[E[6]+.02,rv(chur,15.4),[chur.x,chur.y+.3,6]],
 [L[7]+.45,[0,13,-7],[8,2,7]],[L[7]+1.25,[-10.5,14,9.6],[6.2,-.3,10.5]],[E[7]+.05,[-9.2,13,11],[6.2,-.5,10.5]],[L[8]+.75,[0,6,-19.5],[1.9,3.6,-1]],[E[8],[-1,5,-18],[1.9,3.7,-1]],[L[9]+.45,[15,5.4,-22.5],[16,4,6]],[E[9],[16.5,5,-21],[16,3.9,6]],[L[10]+.35,[4.5,3.8,-7.5],[-7,2.3,0]],[60,[3,3.3,-6],[-8,2.3,0]]];
function camAt(t){const[a,b,u]=lerpKey(CK,t);const p=a[1].map((v,i)=>mix(v,b[1][i],u)),q=a[2].map((v,i)=>mix(v,b[2][i],u));return[p,q]}
function cam(t){let p=[0,0,0],q=[0,0,0],n=0;const w=(t>tun0-.2&&t<tun1+.3)?.03:.09;for(let k=-3;k<=3;k++){const[a,b]=camAt(Math.max(0,t+k*w/1.5)),g0=Math.exp(-k*k/4);n+=g0;for(let i=0;i<3;i++){p[i]+=a[i]*g0;q[i]+=b[i]*g0}}C.position.set(p[0]/n,p[1]/n,p[2]/n);C.lookAt(q[0]/n,q[1]/n,q[2]/n)}
// ---- 2D overlay
const AB='"Archivo Black"',PO='Poppins';
const rr=(x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
function sign(lines,x,y,u,o={}){if(u<=0)return;const s=back(u),z=o.z||74,pad=34;g.save();g.translate(x,y);g.scale(s,s);g.textAlign='center';g.textBaseline='alphabetic';let w=0;lines.forEach(([t,k])=>{g.font=`${z*(k||1)}px ${AB}`;w=Math.max(w,g.measureText(t).width)});const h=lines.reduce((a,[t,k])=>a+z*(k||1)*1.16,0)+pad*1.1;w+=pad*2.2;
 g.shadowColor='#0006';g.shadowBlur=26;g.shadowOffsetY=12;rr(-w/2,-h/2,w,h,26);g.fillStyle=o.bg||'#0f7a4d';g.fill();g.shadowColor='transparent';rr(-w/2+9,-h/2+9,w-18,h-18,19);g.lineWidth=5;g.strokeStyle=o.fg||'#fff';g.stroke();let yy=-h/2+pad*.55;for(const[t,k,c]of lines){yy+=z*(k||1)*1.16;g.font=`${z*(k||1)}px ${AB}`;g.fillStyle=c||o.fg||'#fff';g.fillText(t,0,yy-z*(k||1)*.2)}g.restore()}
function proj(x,y,z){const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)/2*W,(1-v.y)/2*H,v.z]}
function tag(s,x,y,z,u,o={}){const[a,b,c]=proj(x,y,z);if(c>1||u<=0)return;sign([[s]],cl(a,190,890),b,u,{z:o.z||50,bg:o.bg||'#fff',fg:o.fg||'#1c2342'})}
const win1=(t,a,b)=>cl(Math.min((t-a)/.22,(b-t)/.16));
function captions(t){for(const r of J)for(let k=0;k<r.cap.length;k++){const a=r.cap[k][0],b=k+1<r.cap.length?r.cap[k+1][0]:r.e+.18;if(t<a||t>=b)continue;const s=r.cap[k][1];g.save();g.translate(540,1420);const q=.86+.14*cl((t-a)/.09);g.scale(q,q);let z=72;g.font=`700 ${z}px ${PO}`;let w=g.measureText(s).width;if(w>840){z*=840/w;g.font=`700 ${z}px ${PO}`;w=840}g.textAlign='center';g.textBaseline='middle';g.fillStyle='#1c2342f0';rr(-w/2-36,-60,w+72,116,58);g.fill();g.fillStyle='#fff';g.fillText(s,0,2);g.restore();return}}
window.f=t=>{
 const[a,b,u]=lerpKey(TOD,t),top=a[1].clone().lerp(b[1],u),hor=a[2].clone().lerp(b[2],u),night=mix(a[6],b[6],u);
 sun.color.copy(a[3]).lerp(b[3],u);sun.intensity=mix(a[4],b[4],u);hemi.intensity=mix(a[5],b[5],u);hemi.color.copy(hor).lerp(new T.Color(0xffffff),.5);hemi.groundColor.copy(top).multiplyScalar(.7);S.fog.color.copy(hor).lerp(top,.25);
 cam(t);const inTun=C.position.x>XW&&C.position.x<XE&&C.position.y<2.6&&Math.abs(C.position.z)<1.3;
 const dir=new T.Vector3();C.getWorldDirection(dir);const D=Math.min(26,Math.max(8,C.position.y+12)),fx=C.position.x+dir.x*D,fz=C.position.z+dir.z*D;sun.target.position.set(fx,0,fz);sun.position.set(fx-24,42,fz-34);sun.target.updateMatrixWorld();
 const cW=new T.Color(0x3d5486).lerp(new T.Color(0x18204a),night);winMat.color.copy(cW);litMat.color.set(0xffe2a0).lerp(new T.Color(0xffc648),night);
 sea.material.color.set(0x4a93bd).lerp(new T.Color(0x1f3568),night);
 // vehicles and gates
 const tr0=cw(2,'One lane')-.55;train.visible=t>5.1&&t<n1;train.position.x=XW+8-(t-tr0)*13;
 const gw=ss((t-(cw(3,'the gates')-.1))/.7),reopen=ss((t-(n2-.35))/.35);setGate(PW,1-gw+reopen*gw,t<n1?(t<tr0+2.2):(reopen<.5));
 const fin=ss((t-(L[10]-.1))/.9);setGate(PE,1-fin,t>L[10]-.3);
 hero.position.set(t<tun0?mix(-66,XW-4.2,ss((t-(n1-.9))/1.9)):t<tun1+.3?C.position.x+7.5:12+ (t-tun1)*2,0,t<tun0?0:0);hero.position.x=t<tun0-.3?hero.position.x:t<tun1+.2?mix(XW-4.2,XE+16,ss((t-tun0+.3)/(tun1+.1-tun0))):Math.min(31,XE+16+(t-tun1-.2)*4);hero.visible=t>n1-1&&t<L[10]-1||t>=L[10]-1;
 if(t>L[10]-1){hero.position.set(XE+4.6-.0,0,-.0);hero.rotation.y=Math.PI}else hero.rotation.y=0;
 car2.position.set(-52.6,0,2.1);car3.position.set(-55,0,2.1);car2.visible=car3.visible=t<n1-.2;box;
 boats.forEach((q,i)=>{q.position.y=-.55+.08*Math.sin(t*1.7+i);q.rotation.z=.03*Math.sin(t*1.3+i)});flagp.rotation.y=.18*Math.sin(t*5);
 // rooms
 DR.forEach((r,i)=>{const o=(t-c6[i]+.12)/.55,q=ss(o);r.P.visible=q<.999;r.P.position.set(r.x+(i%3?-1:1)*q*3.2,r.y+q*q*2.5,F0-.05-q*7);r.P.rotation.set(q*1.4,q*.9,q*.5);r.P.scale.setScalar(1-.8*q);r.G.visible=t>L[5]&&t>c6[i]-.3;r.G.p.arms[1].rotation.x=-1.6-.6*Math.sin(t*9);r.G.p.position.y=.14+.06*Math.abs(Math.sin(t*6))});
 post.G.e.rotation.y=.4*Math.sin(t*3);post.G.e.position.y=2.35+.1*Math.sin(t*4);wash.G.d.forEach((d,i)=>d.rotation.z=-t*(5+i%3));
 // walkway
 const lo=ss((t-L[7]-.5)/.8),lc=ss((t-L[8]-.1)/.5);{const k=Math.max(.001,1-(lo-lc));lid.scale.x=k;lid.position.x=7.9-2.85*k}
 kids.forEach((k,i)=>{k.position.x=TX-.55+(i%2)*.95;k.position.z=8.0+((t-L[7]+i*.52)*1.7)%4.8;walk(k,t+i*.3)});
 // snow
 const heavy=ss((t-L[8]+.4)/.7)*(1-ss((t-E[8])/.6));snow.material.opacity=inTun?0:.55+.45*heavy;snow.material.size=.16+.1*heavy;const n=Math.floor(NS*(.22+.78*heavy)),sp=mix(2.2,6,.0);
 const bx=C.position.x+dir.x*15,by=C.position.y+dir.y*15,bz=C.position.z+dir.z*15,wr=(v,c,s)=>c+(((v-c)%s+s*1.5)%s)-s/2;for(let i=0;i<NS;i++){const s=sb[i];sn[i*3]=wr(s[0]*30+Math.sin(t*s[3]+i)*.5-t*1.5,bx,30);sn[i*3+1]=i<n?wr(s[1]*30-t*3.2*s[3],by,30):-90;sn[i*3+2]=wr(s[2]*30,bz,30)}sg.attributes.position.needsUpdate=true;
 ruler.visible=t>L[8]-.5&&t<L[9]+.6;const fu=ss((t-cw(8,'since')+.1)/2.1);fill.scale.y=Math.max(.01,RHT*fu);fill.position.y=.2+RHT*fu/2;
 // resident without a coat
 const A=[[cw(9,'mail'),post,1.0],[cw(9,'buy'),shop,-.6]];guy.visible=t>L[9]-.2&&t<cw(9,'and get')+.1;{const h=ss((t-cw(9,'buy')+.35)/.5),x0=post.x-1.1,x1=shop.x+.3;guy.position.set(mix(x0,x1,h),RH+.14+Math.sin(h*Math.PI)*.5,F0+.5);guy.rotation.y=Math.PI+(h>0&&h<1?-1:0);guy.legs[0].rotation.x=h>0&&h<1?Math.sin(t*14)*.6:0;guy.legs[1].rotation.x=-guy.legs[0].rotation.x;guy.arms[1].rotation.x=-2.2}
 S.updateMatrixWorld();R.setClearColor(0,0);R.render(S,C);
 // compose
 const gr=g.createLinearGradient(0,0,0,H*.62);gr.addColorStop(0,'#'+top.getHexString());gr.addColorStop(1,'#'+hor.getHexString());g.fillStyle=gr;g.fillRect(0,0,W,H);
 if(night>.55){g.fillStyle=`rgba(255,255,255,${(night-.55)*2})`;for(let i=0;i<90;i++){const s=sb[i];g.beginPath();g.arc(s[0]*W,s[1]*H*.45,1.5+s[2]*2.4,0,7);g.fill()}}
 g.drawImage(R.domElement,0,0);
 if(night>.6&&t>n1&&t<n2){/* clock */const hh=win1(t,n1+.55,n2-.2),q=back(hh);if(hh>0){g.save();g.translate(540,430);g.scale(q,q);g.shadowColor='#0008';g.shadowBlur=30;rr(-270,-120,540,240,34);g.fillStyle='#11152f';g.fill();g.shadowColor='transparent';g.lineWidth=6;g.strokeStyle='#ff5a4f';g.stroke();g.textAlign='center';g.font=`150px Anton`;g.fillStyle='#ff5a4f';const late=t>cw(3,'Miss');g.fillText(late?'11:00':'10:45',-40,40);g.font=`700 52px ${PO}`;g.fillText('PM',185,38);g.font=`700 34px ${PO}`;g.fillStyle='#fff';g.fillText(late?'gates locked':'last winter opening ends',0,95);g.restore()}}
 // signs
 sign([['NEARLY A WHOLE TOWN',.52],['ONE BUILDING',1]],540,330,win1(t,-.3,2.55),{z:92});
 {const u=win1(t,cw(1,'road in'),5.0),k=ss((t-cw(1,'road in')-.1)/.9);if(u>0){const[a,b]=proj(XW,1.5,0),[c,d]=proj(mix(XW,XE,k),1.5,0);g.globalAlpha=u;g.lineCap='round';for(const[w,s]of[[26,'#1c2342'],[14,'#ffd23f']]){g.strokeStyle=s;g.lineWidth=w;g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()}g.beginPath();g.arc(c,d,22,0,7);g.fillStyle='#ff4b4b';g.fill();g.lineWidth=7;g.strokeStyle='#fff';g.stroke();g.globalAlpha=1;sign([['THE ONLY',.62],['ROAD IN',1]],540,330,u,{z:92})}}
 sign([['WHITTIER TUNNEL',.72],[t<cw(2,'One lane')?'2.5 MILES':t<cw(2,'Shared')?'1 LANE':'CARS + TRAINS',1.15]],540,330,win1(t,L[2]-.05,E[2]+.2),{z:86});
 sign([['WHITTIER',1.15],[t>cw(4,'Popul')?'POP. 272':'ALASKA',.8],...(t>cw(4,'Popul')?[['2020 census',.36]]:[])],540,330,win1(t,cw(4,'Whittier'),E[4]+.15),{z:104});
 {const u=win1(t,L[5]+.1,E[5]+.12),v=cw(5,'14 floors'),fl=Math.round(1+13*ss((t-v+.85)/.85));if(u>0){const up=t>v-.85;sign([[up?`${fl} FLOORS`:'FINISHED 1957',1]],540,330,u,{z:96});if(up){const y=fl*FL,[x0,y0]=proj(4.7,y,F0),[x1,y1]=proj(27.3,y,F0);g.strokeStyle='#ff4b4b';g.lineWidth=9;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()}}}
 const NM=['POST OFFICE','GROCERY','LAUNDROMAT','CHURCH'];for(let i=0;i<4;i++){const e=i<3?c6[i+1]-.05:E[6]+.05;tag(NM[i],DR[i].x,DR[i].y+1.72,F0,win1(t,c6[i]+.05,e),{z:66,bg:['#2f58a8','#d8433b','#2a8f86','#7d4fa8'][i],fg:'#fff'})}
 tag('SCHOOL',4.3,2.6,14.2,win1(t,L[7]+1.0,E[7]+.1),{z:52,bg:'#d8433b',fg:'#fff'});tag('HOME',5,2.6,6.6,win1(t,L[7]+1.0,E[7]+.1),{z:52,bg:'#2f58a8',fg:'#fff'});
 {const u=win1(t,cw(8,'since')-.2,E[8]+.15);sign([[`${Math.round(20*fu)}${fu>.99?'+':''} FEET`,1.1],['of snow a year',.5],['season total, not depth',.32]],540,330,u,{z:100});}
 {const it=[['MAIL',cw(9,'mail')],['GROCERIES',cw(9,'buy')],['CLASS',cw(9,'class')-.25]],u=win1(t,L[9]+.1,E[9]+.2);if(u>0){const q=back(u);g.save();g.translate(540,340);g.scale(q,q);g.shadowColor='#0006';g.shadowBlur=26;rr(-330,-190,660,t>cw(9,'without')?470:360,30);g.fillStyle='#fffdf6';g.fill();g.shadowColor='transparent';g.textAlign='left';it.forEach(([s,a],i)=>{g.font=`58px ${AB}`;g.fillStyle='#1c2342';g.fillText(s,-180,-95+i*105);g.lineWidth=7;g.strokeStyle='#1c2342';g.strokeRect(-280,-146+i*105,58,58);const k=cl((t-a)/.2);if(k>0){g.strokeStyle='#17a05c';g.lineWidth=15;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-272,-118+i*105);g.lineTo(-272+20*Math.min(1,k*2),-118+i*105+22*Math.min(1,k*2));if(k>.5)g.lineTo(-252+46*(k*2-1),-96+i*105-54*(k*2-1));g.stroke()}});if(t>cw(9,'without')){g.textAlign='center';g.fillStyle='#d8433b';g.font=`58px ${AB}`;const z=back((t-cw(9,'without'))/.22);g.translate(0,228);g.scale(z,z);g.fillText('COAT: NOT NEEDED',0,0)}g.restore()}}
 sign([['TUNNEL',1],['CLOSED',1]],540,360,win1(t,L[10]+.55,99),{z:120,bg:'#c9302c'});
 captions(t);
 if(t>L[5]&&t<E[9]){g.font=`500 28px ${PO}`;g.textAlign='center';g.fillStyle='#1c2342b0';rr(310,1498,460,50,25);g.fill();g.fillStyle='#fff';g.fillText('Simplified model, not to scale',540,1533)}
};
f(0);window.ok=1;
