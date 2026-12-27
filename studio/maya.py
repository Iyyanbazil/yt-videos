"""Lost Maya city Short: a code-drawn laser scan. The city layout is invented and labelled as a sketch on screen."""
from kit import *
T=json.load(open('maya.json'));DUR=round(T[-1]['e']+.75,2)
L=[r['t'] for r in T]
cap=lambda i,s:next(q for q,x in T[i]['cap'] if x.startswith(s))
BG=np.array([7,16,18],np.uint8);CREAM=(.98,.95,.86);LIME=(.72,1,.35);AMB=(1,.72,.22);RED=(1,.33,.25);CY=(.25,.85,.95)
rg=np.random.default_rng(7)
# ---------- terrain ----------
N=760;R=250.;g=np.linspace(-R,R,N,dtype=np.float32);GX,GY=np.meshgrid(g,g)
def noise(n,cell,seed):
    r=np.random.default_rng(seed).random((n//cell+3,n//cell+3)).astype(np.float32);return cv2.resize(r,(n,n),interpolation=cv2.INTER_CUBIC)
Z=7*noise(N,190,1)+3*noise(N,70,2)+.5*noise(N,12,3)
flat=np.zeros_like(Z)
def plat(cx,cy,w,h,z,rot=0,soft=3):
    a=math.radians(rot);x=(GX-cx)*math.cos(a)+(GY-cy)*math.sin(a);y=-(GX-cx)*math.sin(a)+(GY-cy)*math.cos(a)
    return np.clip((np.minimum(w/2-abs(x),h/2-abs(y))+soft)/soft,0,1)
def slab(cx,cy,w,h,top,rot=0):
    global Z;m=plat(cx,cy,w,h,top,rot);Z=Z*(1-m)+np.maximum(Z*0+top,0)*m
def pyr(cx,cy,w,h,steps,rot=0):
    global Z;a=math.radians(rot);x=(GX-cx)*math.cos(a)+(GY-cy)*math.sin(a);y=-(GX-cx)*math.sin(a)+(GY-cy)*math.cos(a)
    d=1-np.maximum(abs(x),abs(y))/(w/2);s=np.clip(d,0,1);q=np.ceil(s*steps)/steps*h;stair=(abs(x)<w*.09)&(y>0)&(d>0)
    q=np.where(stair,np.minimum(h,np.clip(d,0,1)*h*1.12+h/steps*.7),q);Z=np.where(d>0,np.maximum(Z,base(cx,cy)+q),Z)
def base(x,y):return float(Z[int((y+R)/(2*R)*(N-1)),int((x+R)/(2*R)*(N-1))])
slab(0,0,150,110,8,12);slab(-95,80,80,60,9,12);slab(120,-125,95,75,8,12)
CW=plat(62,-66,14,125,0,-42);Z=Z*(1-CW)+8.6*CW
PYR=[(-52,-22),(48,28),(-100,88)]
pyr(-52,-22,50,33,7,12);pyr(48,28,42,27,6,12);pyr(-100,88,34,21,5,12);pyr(120,-140,42,25,6,12);pyr(6,-44,28,12,3,12);pyr(150,-105,24,11,3,12)
BC=(8,34)
for k in(-1,1):
    a=math.radians(12);x,y=BC[0]+k*10*math.cos(a),BC[1]+k*10*math.sin(a);m=plat(x,y,7.5,36,0,12,1.5);Z=np.maximum(Z,(8+7*m)*(m>0))
RES=(-118,-70);rr2=np.hypot((GX-RES[0])/36,(GY-RES[1])/25);wat=rr2<1;Z=np.where(rr2<1.25,np.where(wat,0.,Z*np.clip((rr2-1)*4,0,1)+4*np.exp(-((rr2-1.1)/.08)**2)),Z)
HOU=[]
while len(HOU)<230:
    x,y=rg.uniform(-238,238,2)
    if math.hypot(x,y)<78 or math.hypot(x+118,y+70)<52 or math.hypot(x-120,y+125)<58 or math.hypot(x+95,y-80)<48:continue
    if any(math.hypot(x-a,y-b)<13 for a,b in HOU):continue
    HOU.append((x,y));w=rg.uniform(7,13);pyr(x,y,w,rg.uniform(2,4.6),2,rg.uniform(0,40))
gy,gx=np.gradient(Z,g[1]-g[0]);sh=np.clip((1+(-gx*.75-gy*.55))/np.sqrt(1+gx**2+gy**2),.18,1.7)
st=np.array([[14,52,62],[28,104,104],[214,136,58],[250,196,96],[255,240,205]],float);zz=np.clip(Z/38,0,1);pos=np.array([0,.2,.31,.6,1])
COL=np.stack([np.interp(zz,pos,st[:,k]) for k in range(3)],2)*sh[...,None];COL[wat]=(40,170,215)
GP=np.stack([GX,GY,Z],2).reshape(-1,3).astype(np.float32);GC=np.clip(COL,0,255).reshape(-1,3).astype(np.float32)
lo=cv2.erode(Z,np.ones((3,3)));drop=(Z-lo).reshape(-1);ex=[];ec=[]
for k in range(1,14): # fill steep faces so walls look solid
    q=drop>k*.75;p=GP[q].copy();p[:,2]-=k*.75;ex.append(p);ec.append(GC[q]*(.62 if k>1 else .8))
GP=np.vstack([GP]+ex);GC=np.vstack([GC]+ec)
# road and fields (top view scene)
road=lambda y:206+15*np.sin(y/95.)
RD=np.abs(GP[:,0]-road(GP[:,1]))<5.5
FD=np.zeros(len(GP),bool)
for fx,fy,w,h in[(150,70,60,60),(150,140,60,56),(168,-20,40,64),(86,150,46,56),(150,208,60,50)]:
    FD|=(abs(GP[:,0]-fx)<w/2)&(abs(GP[:,1]-fy)<h/2)&~RD
FC=np.where((np.floor(GP[:,1]/4)%2)[:,None]>0,[[150,196,72]],[[96,146,52]]).astype(np.float32)
# ---------- canopy ----------
nt=2300;tx,ty=rg.uniform(-248,248,(2,nt));tr=rg.uniform(6,11,nt);th=rg.uniform(17,27,nt);m=64
u=rg.random((nt,m))*2*np.pi;v=np.sqrt(rg.random((nt,m)))
bz=Z[((ty+R)/(2*R)*(N-1)).astype(int),((tx+R)/(2*R)*(N-1)).astype(int)]
CP=np.stack([tx[:,None]+tr[:,None]*v*np.cos(u),ty[:,None]+tr[:,None]*v*np.sin(u),np.minimum(bz,9)[:,None]+th[:,None]-2+tr[:,None]*.75*np.sqrt(1-v*v)],2).reshape(-1,3).astype(np.float32)
sd=(.45+.55*np.sqrt(1-v*v)-.25*v*np.cos(u))[...,None]*rg.uniform(.75,1.15,(nt,1,1));CC=np.clip(sd*np.array([70,190,92]),18,255).reshape(-1,3).astype(np.float32)
TD=np.repeat(rg.random(nt),m).astype(np.float32)
# ---------- camera ----------
KEY=[(L[1]-.1,(0,0,34),25,38,560),(L[2],(0,0,8),70,34,520),(L[3],(0,0,8),105,36,470),(L[4]-.45,(0,0,8),150,40,430),
 (L[4]+.1,(-52,-22,18),170,27,170),(L[5]-.15,(-46,-18,18),182,27,165),(L[5]+.2,(0,0,8),200,52,240),(L[6]-.15,(0,2,8),208,52,235),
 (L[6]+.2,(8,34,9),226,40,105),(L[7]-.15,(8,34,9),236,40,102),(L[7]+.2,(-118,-70,3),250,44,170),(L[8]-.15,(-118,-70,3),262,44,165),
 (L[8]+.7,(0,0,6),290,50,600),(L[9],(0,0,6),315,48,590),(L[10]-.2,(10,-5,6),352,34,430),(L[10]+.9,(84,10,0),360,82,560),(L[11]+.2,(84,10,0),366,82,540),(DUR+1,(84,10,0),370,80,540)]
def camera(t):
    if t<=KEY[0][0]:return KEY[0][1:]
    for a,b in zip(KEY,KEY[1:]):
        if t<b[0]:
            q=(t-a[0])/(b[0]-a[0]);q=ease(q) if b[4]/a[4]<.8 or b[4]/a[4]>1.25 or b[0]-a[0]<1.2 else q
            return tuple(lerp(x,y,q) for x,y in zip(a[1],b[1])),lerp(a[2],b[2],q),lerp(a[3],b[3],q),lerp(a[4],b[4],q)
F=1500.
def proj(P,cam,cy=800):
    (tx_,ty_,tz),yaw,pit,d=cam;a=math.radians(yaw);p=math.radians(pit)
    x=P[:,0]-tx_;y=P[:,1]-ty_;z=P[:,2]-tz;X=x*math.cos(a)-y*math.sin(a);Y=x*math.sin(a)+y*math.cos(a)
    dep=d+Y*math.cos(p)-z*math.sin(p);up=Y*math.sin(p)+z*math.cos(p);dep2=np.maximum(dep,1)
    return 540+F*X/dep2,cy-F*up/dep2,dep
ZB=[None]
def splat(img,P,Cc,cam):
    """depth-tested square splats; ZB[0] is the frame's depth buffer"""
    x,y,d=proj(P,cam);k=(d>8)&(x>-24)&(x<W)&(y>-24)&(y<H);x=x[k];y=y[k];d=d[k].astype(np.float32);Cc=Cc[k]
    if not len(d):return
    if ZB[0] is None:ZB[0]=np.full((H,W),1e9,np.float32)
    o=np.argsort(-d,kind='stable');xi=x[o].astype(np.int32)+24;yi=y[o].astype(np.int32)+24;d=d[o]
    Cc=np.clip(Cc[o]*np.clip(1.45-d[:,None]/(cam[3]*2.1),.35,1.05),0,255).astype(np.uint32);pk=Cc[:,0]|(Cc[:,1]<<8)|(Cc[:,2]<<16)
    cut=[0]+[int(np.searchsorted(-d,-cam[3]*f)) for f in(1.3,.85,.6,.4)]+[len(d)]
    for i0,i1 in zip(cut,cut[1:]):
        if i1<=i0:continue
        px=max(2,min(22,int(math.ceil(F*.66/d[i0:i1].mean()*1.45))))
        z=np.full((H+24,W+24),1e9,np.float32);q=np.zeros((H+24,W+24),np.uint32);z[yi[i0:i1],xi[i0:i1]]=d[i0:i1];q[yi[i0:i1],xi[i0:i1]]=pk[i0:i1]
        for ax in(0,1):
            have=1
            while have<px:
                sh=min(have,px-have);A=(slice(sh,None),slice(None)) if ax==0 else (slice(None),slice(sh,None));B=(slice(None,-sh),slice(None)) if ax==0 else (slice(None),slice(None,-sh))
                z2=z[B].copy();q2=q[B].copy();m=z2<z[A];np.copyto(z[A],z2,where=m);np.copyto(q[A],q2,where=m);have+=sh
        z=z[24:,24:];q=q[24:,24:];m=z<ZB[0];ZB[0][m]=z[m];v=q[m];img[m]=np.stack([v&255,(v>>8)&255,(v>>16)&255],1).astype(np.uint8)
def tag(c,cam,p,s,u,col=AMB,dy=-150,z=84):
    if u<=0:return
    x,y,_=proj(np.array([p],float),cam);x,y=float(x[0]),float(y[0]);q=ease(u);c.set_line_width(5);c.set_source_rgb(*col);c.move_to(x,y);c.line_to(x,y+dy*q);c.stroke();c.arc(x,y,9,0,7);c.fill()
    pop(c,s,min(max(x,300),780),y+dy-18,z,col,u,stroke=16,sc=(.02,.05,.06))
def plane(c,cam,p,s=26):
    pts=np.array([[0,1.2,0],[.14,.5,0],[1.4,.1,0],[1.4,-.15,0],[.14,-.05,0],[.1,-.8,0],[.5,-1.05,0],[.5,-1.2,0],[0,-1.1,0]]);pts=np.vstack([pts,pts[::-1]*[-1,1,1]])
    x,y,_=proj(pts*s+np.array(p),cam);c.move_to(x[0],y[0])
    for a,b in zip(x[1:],y[1:]):c.line_to(a,b)
    c.close_path();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(.05,.1,.12);c.set_line_width(3);c.stroke()
def searchpage(c,t,pg,hit,zoom=1,shift=0):
    c.save();c.translate(540,860);c.scale(zoom,zoom);c.translate(-540,-860)
    rr(c,72,470,936,860,34);c.set_source_rgb(.965,.97,.96);c.fill()
    for k,q in enumerate([(1,.42,.36),(1,.78,.3),(.4,.8,.45)]):c.arc(120+k*36,512,11,0,7);c.set_source_rgb(*q);c.fill()
    rr(c,112,548,856,82,41);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(.72,.76,.76);c.set_line_width(3);c.stroke()
    text(c,'campeche laser survey data',160,602,38,(.15,.2,.22),'Poppins',0);c.arc(916,586,14,0,7);c.set_source_rgb(.2,.4,.45);c.set_line_width(6);c.stroke();c.move_to(926,597);c.line_to(938,609);c.stroke()
    r=np.random.default_rng(pg)
    c.save();c.rectangle(72,640,936,560);c.clip()
    for k in range(4):
        y=690+k*135+shift;h=(k==1 and hit>0)
        if h:
            q=ease(hit);rr(c,96,y-48,888,130,18);c.set_source_rgba(1,.80,.25,.55*q);c.fill();text(c,'Forest laser survey, Campeche',122,y+2,44,(.05,.25,.45),'Poppins',0)
            c.set_source_rgb(.55,.6,.6);rr(c,122,y+24,700,14,7);c.fill();rr(c,122,y+50,560,14,7);c.fill()
        else:
            c.set_source_rgb(.35,.5,.72);rr(c,122,y-24,r.uniform(380,720),24,10);c.fill();c.set_source_rgb(.78,.81,.81);rr(c,122,y+18,r.uniform(640,800),13,6);c.fill();rr(c,122,y+42,r.uniform(400,700),13,6);c.fill()
    c.restore()
    for k in range(-2,3):
        n=pg+k
        if n<1:continue
        x=540+k*110
        if k==0:c.arc(x,1262,42,0,7);c.set_source_rgb(*RED);c.fill()
        text(c,str(n),x,1262+17,46,(1,1,1) if k==0 else (.3,.4,.42),'Archivo Black')
    c.restore()
def cursor(c,x,y):
    c.move_to(x,y)
    for a,b in[(0,62),(15,49),(26,74),(38,69),(27,45),(47,44)]:c.line_to(x+a,y+b)
    c.close_path();c.set_source_rgb(0,0,0);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke()
MP=[]
for f in json.load(open('world.json'))['features']:
    gg=f['geometry']
    for p in([gg['coordinates']] if gg['type']=='Polygon' else gg['coordinates']):
        q=np.array(p[0],float)
        if q[:,0].max()>-125 and q[:,0].min()<-50 and q[:,1].max()>0 and q[:,1].min()<55 and q[:,0].min()>-179.9:MP.append((f['properties']['name'],np.stack([np.radians(q[:,0]),-np.log(np.tan(np.pi/4+np.radians(q[:,1])/2))],1)))
MX,MY=math.radians(-89.3175),-math.log(math.tan(math.pi/4+math.radians(18.9025)/2));MAPT=L[1]+1.3
def locator(t):
    s,c=surf();c.set_source_rgb(.03,.09,.11);c.paint();u=ease((t-L[1]-.1)/1.15);z=1500*math.exp(1.5*u);ox=lerp(-.13,0,u);oy=lerp(-.05,0,u)
    c.set_line_join(C.LINE_JOIN_ROUND)
    for n,q in MP:
        P=(q-(MX+ox,MY+oy))*z+(540,820);c.move_to(*P[0])
        for a in P[1:]:c.line_to(*a)
        c.close_path();c.set_source_rgb(*((.16,.52,.34) if n=='Mexico' else (.10,.22,.25)));c.fill_preserve();c.set_source_rgb(.03,.09,.11);c.set_line_width(3);c.stroke()
    x,y=540-ox*z,820-oy*z
    for k in range(3):
        q=(t*1.1+k/3)%1;c.arc(x,y,20+110*q,0,7);c.set_source_rgba(*AMB,1-q);c.set_line_width(6);c.stroke()
    c.arc(x,y,17,0,7);c.set_source_rgb(*AMB);c.fill()
    pop(c,'2013',540,270,210,CREAM,(t-L[1]+.1)/.25,stroke=22);pop(c,'CAMPECHE, MEXICO',540,370,72,LIME,(t-L[1]-.2)/.25,stroke=14)
    captions(c,T,t,1450,86,(1,1,1),'Archivo Black',18,(.02,.05,.06));return out(s)
P16=cap(0,'page');LOOK=cap(3,'and looked')
def frame(t):
    if L[1]-.12<=t<MAPT:return locator(t)
    ZB[0]=None;img=np.empty((H,W,3),np.uint8);img[:]=BG;cam=camera(t)
    open_=t<L[1]-.12;end=t>=L[11]-.1
    if open_ or end:
        # dim city behind the page
        cc=((0,0,8),20+t*3,34,470);splat(img,GP[::3],GC[::3]*.42,cc)
        s,c=surf(img)
        if open_:
            pg=min(16,1+int(15*ease((t-.0)/(P16+.1))**.8));fl=(P16-t)
            searchpage(c,t,pg,(t-P16-.15)/.3,1+.05*ease(t/4),0 if fl<0 else -((t*16)%1)*40)
            if t>P16+.05:
                q=ease((t-P16)/.5);cursor(c,lerp(900,640,q),lerp(1240,800,q))
            pop(c,'LOST CITY',540,225,176,CREAM,.6+t/.2,stroke=22);pop(c,'FOUND ON PAGE 16',540,395,122,AMB,.6+(t-.05)/.2,stroke=20)
        else:
            searchpage(c,t,16+min(3,int(max(0,t-L[11]-.35)/.5)),0,1)
            pop(c,"WHAT'S ON",540,225,170,CREAM,(t-L[11]+.1)/.25,stroke=22);pop(c,'THE NEXT PAGE?',540,395,132,AMB,(t-L[11]-.2)/.25,stroke=20)
    else:
        top=ease((t-L[10])/1.0) if t>L[10] else 0
        if t>LOOK-.1:
            G=GC
            if top>0:
                G=GC.copy();G[RD]=G[RD]*(1-top)+np.array([236,232,214])*top;G[FD]=G[FD]*(1-top)+FC[FD]*top
            if L[9]+1.6<t<L[10]:G=GC*.62
            splat(img,GP,G,cam)
        if t<L[4]+.2:
            if t<LOOK:
                sx=-262+ (t-MAPT)/(L[2]-MAPT-.1)*530
                k=(CP[:,0]<sx-14) if t<L[2] else slice(None);splat(img,CP[k],CC[k],cam)
                if t<L[2]:
                    # freshly scanned strip glows
                    q=(CP[:,0]<sx)&(CP[:,0]>sx-14);splat(img,CP[q],np.broadcast_to(np.array([190,255,110],np.float32),(q.sum(),3)),cam)
            else:
                q=np.clip((t-LOOK)*1.15-TD*.55-(CP[:,0]+250)/500*.45,0,1);k=q<.98;P=CP[k].copy();P[:,2]+=q[k]**2*190
                kk=TD[k]*7%1>q[k];splat(img,P[kk],CC[k][kk],cam)
        s,c=surf(img)
        if t<L[2]:
            y0=math.sin(t*2)*6;z0=118;X0,Y0,_=proj(np.array([[sx,y0,z0]]),cam)
            ys=np.linspace(-240,240,34);a,b,_=proj(np.stack([ys*0+sx,ys,ys*0+16],1),cam);c.set_line_width(2.5)
            for i in range(34):c.set_source_rgba(*LIME,.55 if (i+int(t*30))%3 else .95);c.move_to(X0[0],Y0[0]);c.line_to(a[i],b[i]);c.stroke()
            pl=np.array([sx,y0,z0]);cam2=cam;plane2(c,cam2,pl)
            pop(c,'2013',540,270,210,CREAM,1,stroke=22);pop(c,'CAMPECHE, MEXICO',540,370,72,LIME,1,stroke=14)
            if t>cap(1,'with'):pop(c,'LASER SCAN',540,1290,110,LIME,(t-cap(1,'with'))/.2,stroke=18)
        elif t<LOOK:
            for k,(s1,s2,col,q) in enumerate([('TREES','the goal',LIME,L[2]+.5),('RUINS','not the goal',RED,cap(2,'not'))]):
                if t>q:
                    u=back((t-q)/.25);y=190+k*165;c.save();c.translate(540,y);c.scale(u,u);rr(c,-420,-70,840,140,24);c.set_source_rgba(.03,.08,.09,.88);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(5);c.stroke()
                    c.set_line_width(14);c.set_line_cap(C.LINE_CAP_ROUND)
                    if k==0:c.move_to(-370,2);c.line_to(-345,28);c.line_to(-300,-28)
                    else:c.move_to(-368,-28);c.line_to(-312,28);c.move_to(-312,-28);c.line_to(-368,28)
                    c.stroke();text(c,s1,-255,36,94,CREAM,al=0);text(c,s2,390,16,46,col,'Poppins',al=1);c.restore()
        elif t<L[4]-.25:pop(c,'LOOK UNDER',540,250,150,CREAM,(t-LOOK)/.25,stroke=22);pop(c,'THE TREES',540,400,150,LIME,(t-LOOK-.25)/.25,stroke=22)
        if L[4]<=t<L[5]-.1:tag(c,cam,(-52,-22,41),'PYRAMIDS',(t-L[4])/.25,dy=-190,z=130)
        if L[5]<=t<L[6]-.1:tag(c,cam,(0,4,8),'PLAZAS',(t-L[5])/.25,dy=-260,z=130)
        if L[6]<=t<L[7]-.1:tag(c,cam,(8,34,8),'BALL COURT',(t-L[6])/.25,dy=-300,z=130)
        if L[7]<=t<L[8]-.1:tag(c,cam,(-118,-70,0),'RESERVOIR',(t-L[7])/.25,CY,dy=-260,z=130)
        if L[8]<=t<L[9]-.05:
            pop(c,f'{int(6764*ease((t-L[8])/1.5)):,}',540,330,250,AMB,(t-L[8])/.25,stroke=26);pop(c,'structures in the whole survey',540,410,52,CREAM,(t-L[8]-.3)/.25,f='Archivo Black',stroke=12)
        if L[9]<=t<L[10]-.05:
            n=cap(9,'Valeriana');pop(c,'VALERIANA',540,300,200,CREAM,(t-n+.1)/.25,stroke=24)
            e=cap(9,'By');
            if t>e:
                pop(c,'30,000 to 50,000 people',540,400,74,AMB,(t-cap(9,'30')+.1)/.25,f='Archivo Black',stroke=14);text(c,"researchers' estimate",540,462,42,CREAM,'Poppins',stroke=9,a=ease((t-cap(9,'30'))/.25))
                P=np.array([(x+dx,y+dy,base(x,y)+3) for x,y in HOU for dx,dy in((5,3),(-4,6),(3,-6))]);x,y,_=proj(P,cam);r=np.random.default_rng(2).random(len(P))
                for a,b,q in zip(x,y,r):
                    u=min(1,max(0,(t-e-q*1.8)/.3))
                    if u:
                        f=.75+.25*math.sin(t*6+q*40);c.arc(a,b,13*u,0,7);c.set_source_rgba(1,.7,.2,.28*f);c.fill();c.arc(a,b,4.5*u,0,7);c.set_source_rgba(1,.93,.6,f);c.fill()
        if L[10]<=t:
            q=cap(10,'A highway')
            if t<q:pop(c,'BARELY HIDDEN',540,300,160,CREAM,(t-L[10]-.1)/.25,stroke=22)
            else:
                for k in range(7):
                    yy=((k*75+(t*62)*(1 if k%2 else -1))%500)-250;xx=road(yy)+(2.6 if k%2 else -2.6);x,y,_=proj(np.array([[xx,yy,2.]]),cam);dx=(road(yy+1)-road(yy));c.save();c.translate(x[0],y[0]);c.rotate(math.radians(cam[1])*-1+math.atan2(dx,1));rr(c,-7,-13,14,26,5);c.set_source_rgb(*[RED,CY,AMB][k%3]);c.fill_preserve();c.set_source_rgb(0,0,0);c.set_line_width(2);c.stroke();c.restore()
                f=cap(10,'and people')
                if t<f:tag(c,cam,(float(road(20)),20,2),'HIGHWAY',(t-q)/.25,CREAM,dy=-330,z=130)
                else:tag(c,cam,(150,70,2),'FARM FIELDS',(t-f)/.25,LIME,dy=-250,z=120)
        rr(c,190,1532,700,58,16);c.set_source_rgba(.02,.06,.07,.8);c.fill();text(c,"Artist's sketch, not the real site plan",540,1573,34,(.88,.93,.9),'Poppins')
    captions(c,T,t,1450,86,(1,1,1),'Archivo Black',18,(.02,.05,.06))
    return out(s)
def plane2(c,cam,p):plane(c,cam,p)
def mus(p):music(p,DUR,76,[[73.4,110,146.8,174.6],[58.3,87.3,116.5,146.8],[87.3,130.8,174.6,220],[65.4,98,130.8,164.8]],'mystery',[L[1],LOOK,L[8],L[10],L[11]])
if __name__=='__main__':main(frame,DUR,'maya',mus)
