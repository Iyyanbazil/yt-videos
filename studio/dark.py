"""5 January 2027 Short: how many people live in the dark part of Australia? Night map with real town lights, then a night sky."""
import os
from kit import *
cv2.setNumThreads(1)
T=json.load(open('dark.json'));L=[r['t'] for r in T];E=[r['e'] for r in T];DUR=28.9;CTA=os.environ.get('CTA','SUBSCRIBE');BF='Righteous'
wd=lambda i,s:next(q for q,x in T[i]['w'] if x.startswith(s))
Z=np.load('dark_geo.npz');N=3400;mask=Z['mask'];land=Z['land'];pts=Z['pts'];big=Z['big'];eu=Z['eu'];slots=Z['slots']
seg=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));ez=lambda t,a,b:ease(seg(t,a,b));S_=math.sin;PI=math.pi
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
AM=hx('ffc46b');CY=hx('5fd6ff');CRM=hx('fff3dc');CO=hx('ff6b57')
def fbm(h,w,base,octs,seed):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;s=0
    for k in range(octs):
        q=base*2**k;o+=a*cv2.resize(r.random((q,max(2,q*w//h)),np.float32),(w,h),interpolation=cv2.INTER_CUBIC);s+=a;a*=.55
    return o/s
# ---------- map textures
def build():
    n=fbm(N,N,14,6,1);lf=cv2.GaussianBlur(land,(0,0),1.2).astype(np.float32)/255
    gx=cv2.Sobel(cv2.GaussianBlur(n,(0,0),3),cv2.CV_32F,1,1)*60
    sea=np.array([10,20,52],np.float32)*(0.75+.5*n[...,None]);ld=np.array([30,34,74],np.float32)*(.72+.6*n[...,None])+gx[...,None]*14
    b=sea*(1-lf[...,None])+ld*lf[...,None]
    for k in range(0,N,200):b[k:k+2]+=np.array([8,16,34],np.float32);b[:,k:k+2]+=np.array([8,16,34],np.float32)
    ed=cv2.morphologyEx(land,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)/255
    b+=cv2.GaussianBlur(ed,(0,0),2)[...,None]*np.array([60,120,190],np.float32)+cv2.GaussianBlur(ed,(0,0),16)[...,None]*np.array([90,170,255],np.float32)*2
    l=np.zeros((N,N),np.float32)
    np.add.at(l,(pts[:,1].astype(int).clip(0,N-1),pts[:,0].astype(int).clip(0,N-1)),pts[:,2])
    l=np.minimum(l,4);g=2.6*cv2.GaussianBlur(l,(0,0),1.3)+2.6*cv2.GaussianBlur(l,(0,0),4)+5*cv2.GaussianBlur(l,(0,0),15)
    g=1-np.exp(-1.0*g);b=b+g[...,None]*np.array([255,168,78],np.float32)*.95+(g[...,None]**6)*np.array([10,55,80],np.float32);f=np.minimum(np.minimum(np.arange(N),np.arange(N)[::-1])/420,1).astype(np.float32);f=(f[:,None]*f[None,:])[...,None];b=b*f+np.array([9,17,44],np.float32)*(1-f)
    M=cv2.GaussianBlur(mask,(0,0),1.5);me=cv2.morphologyEx(mask,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8)).astype(np.float32)/255
    me=np.clip(1.6*cv2.GaussianBlur(me,(0,0),2)+2.2*cv2.GaussianBlur(me,(0,0),11),0,1)
    return b.clip(0,255).astype(np.uint8),M,(me*255).astype(np.uint8)
if os.path.exists('dark_tex.npz'):q=np.load('dark_tex.npz');BASE,MK,EDG=q['a'],q['b'],q['c']
else:BASE,MK,EDG=build();np.savez('dark_tex.npz',a=BASE,b=MK,c=EDG)
ys,xs=np.nonzero(mask[::8,::8]);MC=(xs.mean()*8,ys.mean()*8)
ANG=((np.arctan2(*(np.mgrid[0:N:8,0:N:8]-np.array([MC[1],MC[0]])[:,None,None]))/(2*PI)+.5)*250).astype(np.uint8);ANG=cv2.resize(ANG,(N,N),interpolation=cv2.INTER_NEAREST)
# ---------- camera: keys are (time, map x, map y, zoom, tilt, rotation, screen y)
HOME=(1560.,1690.) # a lonely light near the middle
CAM=[(0,2560,2210,1.02,1.02,.32,1010),(1.5,2330,2010,.72,.92,.2,930),(2.9,1700,1740,.395,.62,0,860),(5,1700,1740,.40,.52,-.04,850),(7.5,1700,1740,.41,.42,.03,850),(9.7,1700,1740,.415,.5,.06,850),(12.2,1700,1740,.43,.72,0,880),(14.7,1700,1740,.42,.6,-.05,870),(17.6,1700,1740,.43,.45,.02,860),(19.2,*HOME,20,.9,.5,930)]
def cam(t):
    for a,b in zip(CAM,CAM[1:]):
        if t<=b[0]:
            u=ease(seg(t,a[0],b[0]))
            if b is CAM[-1]:
                u=seg(t,a[0],b[0]);v=u*u*(3-2*u);z=a[3]*(b[3]/a[3])**(u**1.6);k=min(1,v*1.9);k=ease(k);return[lerp(a[1],b[1],k),lerp(a[2],b[2],k),z,lerp(a[4],b[4],v),lerp(a[5],b[5],v),lerp(a[6],b[6],v)]
            return[lerp(a[i],b[i],u) for i in range(1,7)]
    return list(CAM[-1][1:])
Fo=2300.
def homo(c):
    mx,my,z,ti,ro,cy=c;ca,sa=math.cos(ro)*z,S_(ro)*z;ct,st=math.cos(ti),S_(ti)
    R=np.array([[ca,-sa,-mx*ca+my*sa],[sa,ca,-mx*sa-my*ca],[0,0,1]])
    return np.array([[1,-540*st/Fo,540],[0,ct-cy*st/Fo,cy],[0,-st/Fo,1]])@R
def proj(c,x,y,h=0):
    """map point, lifted h screen px. returns screen x, y, scale"""
    mx,my,z,ti,ro,cy=c;dx,dy=(np.asarray(x)-mx)*z,(np.asarray(y)-my)*z;X=dx*math.cos(ro)-dy*S_(ro);Y=dx*S_(ro)+dy*math.cos(ro)
    s=Fo/np.maximum(200,Fo-Y*S_(ti)-h*math.cos(ti)*.9);return 540+X*s,cy+(Y*math.cos(ti)-h*S_(ti)-h*.35)*s,s
# ---------- EU dots matched to slots in the dark area (each dot is 1,000 square km)
def match():
    o=np.argsort(slots[:,0]+.25*slots[:,1]);s=slots[o][:len(eu)];k=64;a=np.argsort(eu[:,0]);b=np.argsort(s[:,0]);r=np.zeros((len(eu),2),np.float32)
    for i in range(0,len(eu),len(eu)//k):
        p=a[i:i+len(eu)//k];q=b[i:i+len(eu)//k];r[p[np.argsort(eu[p,1])]]=s[q[np.argsort(s[q,1])]]
    return r
DST=match();RN=np.random.default_rng(5);DL=(eu[:,0]-eu[:,0].min())/np.ptp(eu[:,0])*.55+RN.random(len(eu))*.18
PAL=np.array([hx(s) for s in('ffd166','ff8c69','7ae0c3','6fb7ff','c79bff','ff9ecb','f4f1de','9be564')]);EUC=PAL[(eu[:,2].astype(int)*5)%8]
PP=slots[RN.permutation(len(slots))[:200]] # 200 people dots, 1,000 people each, spread evenly on purpose (the note says so)
# ---------- sky
SH,SW=2700,2000
def sky():
    y,x=np.mgrid[0:SH,0:SW].astype(np.float32);d=((x-SW/2)*.80-(y-SH*.46)*.60);al=((x-SW/2)*.60+(y-SH*.46)*.80);n=fbm(SH,SW,7,7,11);n2=fbm(SH,SW,10,7,23);n3=fbm(SH,SW,4,4,31)
    d=d+(n3-.5)*330;core=np.exp(-((al+80)/620)**2);w=150+150*core
    n=(n-n.mean())/n.std();n2=(n2-n2.mean())/n2.std();band=np.exp(-(d/w)**2)*(.34+.50*core)*np.clip(.62+.24*n,.15,1.3);dust=np.clip(.45+.75*n2,0,1)*np.exp(-((d+14)/(w*.50))**2);band=band*(1-.80*dust)
    bg=np.stack([14+10*y/SH*2,20+26*y/SH*1.6,52+40*y/SH*1.4],-1)
    o=bg+band[...,None]*np.array([196,160,214],np.float32)+(band**2)[...,None]*np.array([190,120,20],np.float32)+(band*dust)[...,None]*np.array([150,40,20],np.float32)+(np.exp(-(d/(w*2.3))**2)*.24)[...,None]*np.array([60,70,170],np.float32)
    o=np.where(o>130,130+105*(1-np.exp(-(o-130)/190)),o);s=np.zeros((SH,SW),np.float32);r=np.random.default_rng(2)
    for cnt,am,sg in((9000,1.5,.7),(1500,5,.9),(240,20,1.5),(46,90,2.6)):
        q=np.zeros_like(s);Y=r.integers(0,SH,cnt*2);X=r.integers(0,SW,cnt*2);k=r.random(cnt*2)<.35+.9*np.minimum(1,band[Y,X]);np.add.at(q,(Y[k],X[k]),am*r.random(k.sum())**2+am*.15);s+=cv2.GaussianBlur(q,(0,0),sg)
    return (o+np.minimum(s,1.3)[...,None]*np.array([235,240,255],np.float32)).clip(0,255).astype(np.uint8)
if os.path.exists('dark_sky.npy'):SKY=np.load('dark_sky.npy')
else:SKY=sky();np.save('dark_sky.npy',SKY)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None];XX,YY=np.meshgrid(np.linspace(-1,1,W,dtype=np.float32),np.linspace(-1,1,H,dtype=np.float32));VIG=(1-.42*np.clip(XX**2*.55+YY**2*.75-.25,0,1))[...,None]
# ---------- helpers
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.35);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def neon(c,s,x,y,z,col,a=1,al=.5,k=1):
    """glowing sign lettering"""
    if a<=0:return
    font(c,z,BF);w=c.text_extents(s)[4];c.new_path();c.move_to(x-w*al,y);c.text_path(s);p=c.copy_path();c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgba(.01,.02,.07,.75*a);c.set_line_width(z*.24);c.stroke()
    for lw,q in((.20,.16),(.11,.26)):c.append_path(p);c.set_source_rgba(*col,q*a*k);c.set_line_width(z*lw);c.stroke()
    c.append_path(p);c.set_source_rgba(*[.25*v+.75 for v in col],a);c.fill()
def slam(c,s,x,y,z,col,t,a,b,al=.5):
    if not a<=t<b+.25:return
    u=back(seg(t,a,a+.22));q=1-seg(t,b,b+.25);c.save();c.translate(x,y);c.scale(.5+.5*u,.5+.5*u);neon(c,s,0,0,z,col,min(1,seg(t,a,a+.1))*q,al);c.restore()
def small(c,s,y,t,a,b,z=42,col=CRM):
    q=seg(t,a,a+.2)*(1-seg(t,b,b+.2))
    if q>0:
        w=width(c,s,z,BF);c.set_source_rgba(.02,.04,.12,.72*q);rr(c,540-w/2-30,y-z*.98,w+60,z*1.5,z*.75);c.fill();text(c,s,540,y,z,col,BF,a=q)
# ---------- pieces over the map
def pillars(c,cm,t,a):
    if a<=0:return
    c.set_operator(C.OPERATOR_ADD)
    for i,(x,y,p,iv) in enumerate(big[:70]):
        X,Y,s=proj(cm,x,y);h=(26+math.sqrt(p)*.17)*(cm[2]/.4)**.55*s*ez(t,-.5+i*.006,.25+i*.006)
        if not(-60<X<1140 and -50<Y<2000+h):continue
        w=(3+math.sqrt(p)*.006)*(cm[2]/.4)**.4;g=C.LinearGradient(0,Y,0,Y-h);g.add_color_stop_rgba(0,*AM,.95*a);g.add_color_stop_rgba(.5,1,.55,.3,.45*a);g.add_color_stop_rgba(1,1,.4,.3,0);c.set_source(g);c.rectangle(X-w/2,Y-h,w,h);c.fill()
        u=(t*.55+i*.37)%1;c.set_source_rgba(1,.95,.8,a*.8*(1-u));c.arc(X,Y-h*u,w*.55,0,2*PI);c.fill()
        if i<9:glow(c,X,Y,30+math.sqrt(p)*.02,AM,.28*a)
    c.set_operator(C.OPERATOR_OVER)
def eudots(c,cm,t):
    a=L[2]-.02;go=a+1.02;out_=L[3]+.05
    if not a<=t<out_+.5:return
    n=seg(t,a,a+.3);u=np.clip((t-go-DL*.9)/.62,0,1);u=u*u*(3-2*u);ox,oy=1700,1640
    x=(eu[:,0]*.92+ox)*(1-u)+DST[:,0]*u;y=(eu[:,1]*.92+oy)*(1-u)+DST[:,1]*u;h=(1-u)*150+np.sin(PI*u)*190
    X,Y,s=proj(cm,x,y,h);Y=Y-(1-u)*(1-back(n))*400;z=19.8*cm[2]*s*(.78+.2*u);al=min(1,n*2)*(1-seg(t,out_,out_+.45))
    o=np.argsort(Y)
    for k in range(8):
        m=o[(eu[o,2].astype(int)*5)%8==k];c.set_source_rgba(*PAL[k],.93*al);ct=math.cos(cm[3])*.5+.5
        for i in m:c.rectangle(X[i]-z[i]/2,Y[i]-z[i]*ct/2,z[i],z[i]*ct)
        c.fill()
def stadium(c,x,y,r,fill,t):
    c.save();c.translate(x,y);k=.50
    def el(a,dy=0):c.save();c.translate(0,dy);c.scale(a,a*k);c.new_path();c.arc(0,0,1,0,2*PI);c.restore()
    g=C.RadialGradient(0,40,10,0,40,r*1.7);g.add_color_stop_rgba(0,1,.85,.5,.35);g.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(g);c.rectangle(-2*r,-2*r,4*r,4*r);c.fill()
    for j in range(7):el(r*(1-.012*j),46-j*9);c.set_source_rgb(*[v*(.55+.07*j) for v in hx('3a4a86')]);c.fill()
    el(r,-16);c.set_source_rgb(*hx('8fa2e6'));c.fill();el(r*.965,-14);c.set_source_rgb(*hx('1a2250'));c.fill()
    r_=np.random.default_rng(9);n=620;a=r_.random(n)*2*PI;ring=r_.integers(0,7,n);f=r_.random(n)
    for i in range(n):
        if f[i]>fill:continue
        q=r*(.64+.047*ring[i]);yy_=-14+(1-(.64+.047*ring[i])/.96)*40;j=abs(S_(t*7+a[i]*3))*3;c.set_source_rgb(*PAL[i%8]);c.arc(math.cos(a[i])*q,S_(a[i])*q*k+yy_-j,3.7,0,2*PI);c.fill()
    el(r*.6,6);c.set_source_rgb(*hx('3fae5a'));c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke()
    c.save();el(r*.6,6);c.clip()
    for j in range(-4,5,2):c.rectangle(j*r*.14,-r,r*.14,2*r);c.set_source_rgba(1,1,1,.10);c.fill()
    c.restore();c.rectangle(-9,-16,18,42);c.set_source_rgb(*hx('e6d3a0'));c.fill();el(r*.26,6);c.set_source_rgba(1,1,1,.7);c.set_line_width(3);c.stroke()
    for sx_,sy_ in((-.86,-.5),(.86,-.5),(-.97,.35),(.97,.35)):
        X,Y=sx_*r,sy_*r*k-10;c.set_source_rgb(*hx('b9c4ee'));c.rectangle(X-4,Y-r*.48,8,r*.48);c.fill();c.rectangle(X-24,Y-r*.48-30,48,32);c.set_source_rgb(1,1,.92);c.fill();c.set_operator(C.OPERATOR_ADD);glow(c,X,Y-r*.48-14,95,hx('fff0c0'),.55)
        c.move_to(X,Y-r*.48-14);c.line_to(-sx_*r*.1-120,10);c.line_to(-sx_*r*.1+120,20);c.close_path();c.set_source_rgba(1,.96,.75,.07);c.fill();c.set_operator(C.OPERATOR_OVER)
    c.restore()
def people(c,cm,t):
    a=wd(4,'two')-.05;st=L[5];x,y,s=proj(cm,PP[:,0],PP[:,1])
    if not a<=t<E[5]:return
    c.set_operator(C.OPERATOR_ADD)
    for i in range(200):
        n=seg(t,a+i*.003,a+i*.003+.15)
        if n<=0:continue
        g=st+.28+i*.0042;u=ease(seg(t,g,g+.6))
        if u>=1:continue
        sx_,sy_=((285,905) if i%2 else(795,905));X=lerp(x[i],sx_,u);Y=lerp(y[i],sy_,u)-S_(PI*u)*240;tw=.75+.25*S_(t*9+i);glow(c,X,Y,24*n*(1+(1-n)*2),CY,.9*tw);c.set_source_rgba(1,1,1,.95);c.arc(X,Y,4.2,0,2*PI);c.fill()
    c.set_operator(C.OPERATOR_OVER)
CL=[(300,1240,1.0),(1010,420,.9),(1540,240,1.0),(2210,420,1.0),(2700,900,1.1),(3010,1480,1.15),(2990,2120,1.1),(2560,2660,1.15),(2460,3080,.8),(420,2390,1.0)]
def puff(c,x,y,s,a):
    for dx,dy,r in((-62,8,44),(-20,-24,58),(40,-14,52),(82,12,38),(10,16,54)):c.new_sub_path();c.arc(x+dx*s,y+dy*s,r*s,0,2*PI)
    c.set_source_rgba(.80,.87,1,a);c.fill()
def rain(c,cm,t):
    a=L[6]-.05;o=L[7]-.2
    if not a<=t<o+.35:return
    q=seg(t,a,a+.3)*(1-seg(t,o,o+.35))
    for i,(x,y,s) in enumerate(CL):
        u=ez(t,a+.1+i*.03,a+2.3);x1,y1=lerp(x,MC[0],.20*u),lerp(y,MC[1],.20*u);s_=s*(1.1-.35*u)*back(seg(t,a+i*.04,a+.3+i*.04))
        X,Y,_=proj(cm,x1,y1,150);Xg,Yg,_=proj(cm,x1,y1)
        for j in range(16):
            v=(t*2.6+j*.37)%1;rx=X+(-78+j*11)*s_;ry=lerp(Y+30,Yg+30,v);c.move_to(rx,ry);c.line_to(rx-4,ry+26*s_);c.set_source_rgba(.45,.8,1,.9*q*(1-v*.5)*(1-.4*u));c.set_line_width(4);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        puff(c,X,Y,s_,.96*q)
# ---------- outback ground scene
def ground(c,oy,t,lit=1):
    K=hx('060818');g=C.LinearGradient(0,oy-420,0,oy+20);g.add_color_stop_rgba(0,.95,.45,.3,0);g.add_color_stop_rgba(1,.98,.5,.32,.30);c.set_source(g);c.rectangle(0,oy-420,W,440);c.fill()
    c.new_path();c.move_to(-10,oy+700)
    for x in range(-10,1100,10):c.line_to(x,oy-46-26*S_(x*.006+1)-58*max(0,min(1,1.6-abs(x-180)/190)))
    c.line_to(1090,oy+700);c.close_path();c.set_source_rgb(*hx('1b1740'));c.fill()
    c.new_path();c.move_to(-10,oy+1200)
    for x in range(-10,1100,10):c.line_to(x,oy+6*S_(x*.011)+3*S_(x*.05))
    c.line_to(1090,oy+1200);c.close_path();c.set_source_rgb(*K);c.fill()
    # homestead
    hx0=610;c.set_source_rgb(*K);c.rectangle(hx0,oy-120,250,130);c.fill();c.move_to(hx0-52,oy-104);c.line_to(hx0+40,oy-196);c.line_to(hx0+214,oy-196);c.line_to(hx0+304,oy-104);c.close_path();c.fill()
    for q in(-40,292):c.rectangle(hx0+q,oy-108,9,112);c.fill()
    c.rectangle(hx0+180,oy-240,22,60);c.fill()
    c.set_operator(C.OPERATOR_ADD);glow(c,hx0+72,oy-58,230,AM,.55*lit);glow(c,hx0+178,oy-58,150,AM,.35*lit);c.set_operator(C.OPERATOR_OVER)
    for q in(46,154):c.rectangle(hx0+q,oy-84,50,48);c.set_source_rgb(*AM);c.fill();c.set_source_rgb(*K);c.rectangle(hx0+q+22,oy-84,6,48);c.rectangle(hx0+q,oy-63,50,5);c.fill()
    # windmill
    wx,wy=330,oy-372;c.set_line_width(7);c.set_source_rgb(*K)
    for a,b in((-52,-5),(52,5)):c.move_to(wx+a,oy+4);c.line_to(wx+b,wy);c.stroke()
    for j in range(5):y0=oy-20-j*70;w0=52*(1-(j*70+20)/380);w1=52*(1-(j*70+90)/380);c.set_line_width(4);c.move_to(wx-w0,y0);c.line_to(wx+w1,y0-70);c.move_to(wx+w0,y0);c.line_to(wx-w1,y0-70);c.stroke()
    c.move_to(wx,wy-4);c.line_to(wx+112,wy-34);c.line_to(wx+112,wy+34);c.close_path();c.fill()
    for k in range(14):
        a=t*1.5+k*2*PI/14;c.move_to(wx+18*math.cos(a),wy+18*S_(a));c.line_to(wx+80*math.cos(a-.09),wy+80*S_(a-.09));c.line_to(wx+80*math.cos(a+.13),wy+80*S_(a+.13));c.close_path();c.fill()
    c.arc(wx,wy,13,0,2*PI);c.fill()
    # water tank, fence, person looking up
    c.rectangle(440,oy-76,96,80);c.fill()
    for k in range(12):c.rectangle(-20+k*30,oy-38,5,44);c.fill()
    c.rectangle(-20,oy-32,330,4);c.fill();c.rectangle(-20,oy-16,330,4);c.fill()
    px_=985;c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND)
    for a in(-11,11):c.move_to(px_,oy-52);c.line_to(px_+a,oy+2);c.stroke()
    c.set_line_width(26);c.move_to(px_,oy-60);c.line_to(px_-3,oy-98);c.stroke();c.arc(px_-10,oy-128,16,0,2*PI);c.fill();c.save();c.translate(px_-4,oy-140);c.rotate(.5);c.scale(30,7);c.arc(0,0,1,0,2*PI);c.restore();c.fill();c.set_line_width(9);c.move_to(px_-2,oy-94);ar=S_(t*2)*4;c.line_to(px_-34,oy-112+ar);c.line_to(px_-52,oy-150+ar);c.stroke()
def roo(c,x,y,s,ph):
    """hopping kangaroo silhouette"""
    c.save();c.translate(x,y-abs(S_(ph))*62*s);c.scale(s,s);c.rotate(-.12+.2*math.cos(ph*2)*.5);c.set_source_rgb(*hx('060818'));c.new_path();c.move_to(-60,-50);c.curve_to(-40,-104,20,-108,46,-128);c.curve_to(54,-146,58,-160,66,-162);c.line_to(64,-190);c.line_to(76,-168);c.line_to(84,-190);c.line_to(86,-162);c.curve_to(104,-158,116,-146,112,-140);c.curve_to(96,-136,82,-134,72,-116);c.curve_to(58,-88,30,-56,0,-40);c.curve_to(-26,-28,-52,-30,-60,-50);c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(17);c.move_to(-50,-50);c.curve_to(-90,-24,-110,-12,-156,-26+14*S_(ph));c.stroke();c.set_line_width(15);e=S_(ph);c.move_to(-24,-50);c.line_to(8,-26);c.line_to(-22-14*e,-10);c.line_to(20-14*e,0);c.stroke();c.set_line_width(9);c.move_to(44,-104);c.line_to(58,-82);c.line_to(72,-88);c.stroke();c.restore()
CITY=np.random.default_rng(12)
BL=[];_x=-10
while _x<W*.8-30:_w=int(CITY.integers(58,112));BL.append((_x,min(_w,int(W*.8)-_x),int(CITY.integers(190,560)),CITY.random((26,6))));_x+=_w+4
def skyscene(t):
    t0=CAM[-1][0];lk=ez(t,t0+.0,t0+1.5);oy=lerp(1330,1690,lk)-14*seg(t,t0+1.5,DUR) # horizon line
    an=(t-t0)*.9;M=cv2.getRotationMatrix2D((SW/2,SH*.46),an,1.0+.012*(t-t0));M[:,2]+=[540-SW/2,lerp(-1000,-460,lk)+40*seg(t,t0+1.5,DUR)];im=cv2.warpAffine(SKY,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    a=L[9]-.12;b=E[9]+.02;cv=ez(t,a,a+.55)*(1-ez(t,b,b+.35));cw=int(W*.8)
    s,c=surf(im)
    # twinkles and a shooting star
    c.set_operator(C.OPERATOR_ADD);r=np.random.default_rng(4)
    for i in range(26):
        x,y=r.random()*W,r.random()*1350;q=max(0,S_(t*(2+r.random()*3)+i*2));glow(c,x,y,20+14*q,(.85,.9,1),.75*q)
    for s0 in(21.35,):
        u=seg(t,s0,s0+.5)
        if 0<u<1:
            x0,y0=lerp(980,240,u),lerp(260,640,u);g=C.LinearGradient(x0,y0,x0+260,y0-134);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(1,.6,.8,1,0);c.set_source(g);c.set_line_width(7);c.move_to(x0,y0);c.line_to(x0+260,y0-134);c.stroke();glow(c,x0,y0,46,(1,1,1),.9)
    c.set_operator(C.OPERATOR_OVER)
    ground(c,oy,t)
    k=seg(t,20.1,22.9)
    if 0<k<1:roo(c,lerp(-160,640,k),oy+66,1.0,(t-20.1)*7.2)
    if cv>0: # 8 of 10 parts of the screen turn into a bright city sky
        c.save();c.rectangle(0,0,cw,H);c.clip();y0=lerp(-H,0,cv) if t<b else 0;al=1 if t<b else cv
        g=C.LinearGradient(0,0,0,oy);g.add_color_stop_rgba(0,*hx('4a4358'),al);g.add_color_stop_rgba(.6,*hx('93685c'),al);g.add_color_stop_rgba(1,*hx('f0a860'),al);c.set_source(g);c.rectangle(0,y0,cw,oy+30);c.fill()
        for i in range(7):c.set_source_rgba(1,1,.95,.5*al);c.arc((i*211+90)%cw,(i*307+150)%900+y0,2.6,0,2*PI);c.fill()
        rise=(1-cv)*700
        for x,w,h_,wn in BL:
            c.set_source_rgba(*hx('1d1830'),1 if t<b else cv);c.rectangle(x,oy-h_+rise,w,h_+400);c.fill()
            for jj in range(int((h_)//34)):
                for ii in range(int(w//20)-1):
                    if wn[jj%26,ii%6]<.62:c.set_source_rgba(1,.83,.5,al);c.rectangle(x+12+ii*20,oy-h_+rise+16+jj*34,11,18);c.fill()
        c.restore();c.set_source_rgba(1,1,1,.85*cv);c.rectangle(cw-3,0,6,oy+40);c.fill()
        slam(c,'8 in 10',cw/2,640,150,AM,t,a+.2,b-.1);slam(c,'2',cw+108,640,150,CY,t,a+.4,b-.1)
    return s,c,oy
# ---------- constellation like and subscribe
TH=[(-.95,.05),(-.95,.95),(-.5,.95),(-.5,.05),(-.95,.05),None,(-.5,.15),(-.1,-.35),(-.05,-.95),(.2,-1),(.36,-.7),(.26,-.2),(.85,-.2),(1.0,.1),(.86,.42),(.8,.72),(.55,.95),(-.5,.9)]
def cta(c,t):
    a=E[9]+.30
    if t<a:return
    def path(P,x,y,s,u,col):
        seg_=[];[seg_.append((p,q)) for p,q in zip(P,P[1:]) if p and q];n=u*len(seg_)
        c.set_operator(C.OPERATOR_ADD)
        for i,(p,q) in enumerate(seg_):
            v=min(1,max(0,n-i))
            if v<=0:break
            A=(x+p[0]*s,y+p[1]*s);B=(x+lerp(p[0],q[0],v)*s,y+lerp(p[1],q[1],v)*s)
            for lw,o in((16,.16),(5,.9)):c.move_to(*A);c.line_to(*B);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(lw);c.set_source_rgba(*col,o);c.stroke()
            for z in(A,B):glow(c,*z,30,(1,1,1),.9);c.set_source_rgba(1,1,1,1);c.arc(*z,6.5,0,2*PI);c.fill()
        c.set_operator(C.OPERATOR_OVER)
    u=ease(seg(t,a,a+.75));bo=1+.10*S_(PI*seg(t,a+.85,a+1.15))
    c.set_source_rgba(.03,.04,.14,.42*min(1,u*3));rr(c,110,330,860,790,90);c.fill()
    path(TH,540,590,175*bo,u,CY);f=seg(t,a+.8,a+1.0)
    if f>0:
        c.save();c.translate(540,590);c.scale(175*bo,175*bo);c.new_path();m=0
        for p in TH:
            if p is None:c.close_path();m=0;continue
            (c.line_to if m else c.move_to)(*p);m=1
        c.close_path();c.restore();c.set_source_rgba(*CY,.38*f);c.fill()
    P=[(-.93,-.2),(-.5,-.225),(0,-.2),(.5,-.23),(.93,-.2),(1,0),(.93,.2),(.45,.225),(-.05,.2),(-.5,.23),(-.93,.2),(-1,0),(-.93,-.2)];v=ease(seg(t,a+.6,a+1.3));pr=1-.07*S_(PI*seg(t,a+1.55,a+1.85))
    path(P,540,965,345*pr,v,AM);g=seg(t,a+1.15,a+1.4)
    if g>0:
        if t>a+1.7:c.save();c.translate(540,965);c.scale(345*pr,345*pr);[c.line_to(*p) for p in P];c.close_path();c.restore();c.set_source_rgba(*hx('ff8a3c'),.55*seg(t,a+1.7,a+1.85));c.fill()
        neon(c,CTA,540,988,84*pr,AM,g)
# ---------- captions: lit sign lettering, one line at a time
def caps(c,t):
    cur=None
    for i,r in enumerate(T):
        for q,s in r['cap']:
            if (q-.02 if i or q>.2 else 0)<=t<=r['e']+.14:cur=(q,s)
    if not cur:return
    q,s=cur;z=min(88,88*960/width(c,s,88,BF));u=seg(t,q-.02,q+.12) if q>.2 else 1;neon(c,s,540,1395+(1-u)*22,z,AM,.35+.65*u)
def frame(t):
    tS=CAM[-1][0]
    if t<tS:
        cm=cam(t);M=homo(cm);im=cv2.warpPerspective(BASE,M,(W,H),flags=cv2.INTER_LINEAR if cm[2]>.6 else cv2.INTER_AREA,borderValue=(9,17,44)).astype(np.float32)
        on=ez(t,.25,1.3);mk=cv2.warpPerspective(MK,M,(W,H)).astype(np.float32)[...,None]/255
        tr=seg(t,L[1]-.05,L[1]+1.5);ol=seg(t,L[1]-.1,L[1]+.05)*(1-seg(t,18.2,18.8));dry=ez(t,L[6]+.2,L[6]+1.5)*(1-seg(t,18.3,18.9))
        im*=1-.34*on*mk*(1-dry)*(1-seg(t,18.2,18.9))
        if ol>0:
            fl=.12+.20*math.exp(-3.2*max(0,t-L[1]-1.2))*seg(t,L[1]+.8,L[1]+1.25);im+=mk*np.array([60,120,255],np.float32)*fl*tr*(1-dry)*ol
            e_=cv2.warpPerspective(np.where(ANG<=tr*252,EDG,0).astype(np.uint8),M,(W,H)).astype(np.float32)[...,None]/255;im+=e_*np.array([90,205,255],np.float32)*(ol*(1.05-.35*dry))
        if dry>0:im=im*(1-.62*mk*dry)+mk*np.array([196,84,30],np.float32)*dry*(.78+.06*S_(t*5))
        dim=.38*(ez(t,L[3]-.05,L[3]+.3)*(1-ez(t,L[4]+.3,L[4]+.7)))+.5*ez(t,L[5],L[5]+.35)*(1-ez(t,L[6]-.25,L[6]+.1));im*=1-dim
        fog=np.clip(1-yy/.20,0,1)[...,None]*.7;im=im*(1-fog)+np.array([16,26,66],np.float32)*fog;im*=VIG
        s,c=surf(im.clip(0,255).astype(np.uint8));pillars(c,cm,t,(1-.45*ez(t,L[1],L[1]+.5))*(1-ez(t,L[2]-.3,L[2]+.1))+.45*ez(t,L[6],L[6]+.5)*(1-seg(t,17.9,18.3)))
        # opening question mark sits in the dark part itself
        q=(1-seg(t,L[1]-.15,L[1]+.05))
        if q>0:X,Y,z=proj(cm,1640,1600,40);z=300*(1+.06*S_(t*6))*(.8+.25*seg(t,0,2.6));neon(c,'?',min(820,max(300,X)),Y+z*.36,z,CY,q)
        slam(c,'74%',540,400,210,CY,t,wd(1,'three')-.05,E[1]);small(c,'of the land',492,t,wd(1,'three')+.1,E[1],46)
        eudots(c,cm,t);small(c,'All 27 EU countries, true size by area',250,t,L[2]+.15,E[2]+.1,42)
        if t>wd(2,'union')-.1:small(c,'...with room left over',330,t,wd(2,'union')-.05,E[2]+.1,42,CY)
        g1,g2=wd(3,'ten')-.08,wd(3,'one')-.08
        slam(c,'10,000,000?',540,830,150,CRM,t,g1,g2-.12);slam(c,'1,000,000?',540,830,170,CRM,t,g2,L[4]+.28)
        for g,e_ in((g1+.55,g2-.12),(L[4]-.02,L[4]+.28)):
            if g<=t<e_+.25:
                v=seg(t,g,g+.14);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(24);c.set_source_rgba(*CO,1-seg(t,e_,e_+.25));c.move_to(110,860);c.line_to(lerp(110,970,v),lerp(860,700,v));c.stroke()
        k=wd(4,'two')-.05
        if k<=t<L[5]+.2:
            v=1-(1-seg(t,k,k+.6))**3;num=int(round(lerp(1000000,200000,v),-3));slam(c,f'{num:,}',540,420,200,CY,t,k,L[5]-.02);small(c,'people (Bureau of Statistics, 2023: 198,024)',512,t,k+.35,L[5]-.05,38)
        if L[5]-.05<=t<L[6]+.25:
            o=ez(t,L[6]-.2,L[6]+.2)
            for i,x in enumerate((285,795)):
                n=back(seg(t,L[5]+.02+i*.14,L[5]+.42+i*.14));fl=seg(t,L[5]+.75,L[5]+1.75);stadium(c,lerp(540,x,1),900-(1-min(1,n))*900+(n-1)*60*(n>1)+o*1500,238,fl,t)
            small(c,'Melbourne Cricket Ground holds 100,024',548,t,L[5]+.55,E[5]+.1,42);slam(c,'x 2',540,460,150,AM,t,wd(5,'two')-.05,E[5]+.05)
        people(c,cm,t);rain(c,cm,t)
        small(c,'About 70% of Australia is desert or semi-arid',290,t,wd(6,'most'),E[6]+.05,40)
        if t>17.5: # the one light we fall towards
            X,Y,_=proj(cm,*HOME);a=seg(t,17.5,18.1);c.set_operator(C.OPERATOR_ADD);glow(c,X,Y,40+300*ease(seg(t,17.9,18.9)),AM,.95*a);glow(c,X,Y,16+70*ease(seg(t,17.9,18.9)),(1,1,.9),a)
            for i in range(34):
                an=i*2.4;v=((i*.37+t*1.5)%1)**2;r0=90+900*v;r1=r0+260*v*seg(t,17.9,18.7);c.move_to(X+r0*math.cos(an),Y+r0*S_(an));c.line_to(X+r1*math.cos(an),Y+r1*S_(an));c.set_line_width(3+4*v);c.set_source_rgba(.6,.75,1,.5*seg(t,18,18.5)*min(1,v*3));c.stroke()
            c.set_operator(C.OPERATOR_OVER)
        im=out(s)
        q=ez(t,18.5,tS)
        if q>0:
            s2,c2,_=skyscene(tS);b=out(s2);n=lerp(.35,1,q);M2=np.float32([[n,0,540*(1-n)+(0)],[0,n,930*(1-n)]]);b=cv2.warpAffine(b,M2,(W,H),borderMode=cv2.BORDER_REPLICATE);r_=np.hypot(XX*540,(YY+.03)*960);m=np.clip((q*1300-r_)/160+.0,0,1)[...,None];im=(im*(1-m)+b*m).astype(np.uint8)
        s,c=surf(im)
    else:
        s,c,_=skyscene(t);cta(c,t)
    caps(c,t)
    return out(s)
if __name__=='__main__':
    def mus(p):assert os.system(f'python3 dark_audio.py {p} {DUR}')==0
    main(frame,DUR,'dark'+('_fb' if CTA=='FOLLOW' else ''),mus)
