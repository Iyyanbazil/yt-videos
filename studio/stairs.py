"""The water staircase: how an ocean ship climbs 600 ft to Lake Superior. Short: engineering blueprint, cross-sections, plan views."""
from kit import *
T=json.load(open('stairs.json'));DUR=round(T[-1]['e']+.75,2);L=[r['t'] for r in T];E=[r['e'] for r in T]
wd=lambda i,s,k=0:[q for q,x in T[i]['w'] if x.startswith(s)][k]
LINE,GRID,OR,CY,YE,RED,WH=(.80,.91,1),(.42,.66,.86),(1,.45,.16),(.30,.80,.95),(1,.83,.25),(1,.33,.33),(1,1,1)
BG0,BG1=(.035,.165,.29),(.055,.25,.42);DK=(.03,.13,.24)
SB,SX,MO='Saira Condensed ExtraBold','Saira Condensed SemiBold','Share Tech Mono'
def seg(t,a,b):return min(1,max(0,(t-a)/(b-a)))
def ez(t,a,b):return ease(seg(t,a,b))
# ---------- paper
def paper(winter=False):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=np.clip(1-((xx-540)**2/900**2+(yy-850)**2/1500**2),0,1)[...,None]
    a,b=((np.array([.74,.83,.90]),np.array([.93,.97,1])) if winter else (np.array(BG0),np.array(BG1)))
    im=(a+(b-a)*v)*255+cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),1.2)[...,None]*4
    s,c=surf(np.clip(im,0,255).astype(np.uint8))
    for i in range(0,H//40+1):
        for h in(0,1):
            m=i*40
            if h and m>W:continue
            c.move_to(*((m,0) if h else (0,m)));c.line_to(*((m,H) if h else (W,m)));c.set_source_rgba(*((.2,.45,.68) if winter else GRID),.24 if i%5==0 else .10);c.set_line_width(1.5);c.stroke()
    c.rectangle(28,28,W-56,H-56);c.set_source_rgba(*((.1,.3,.5) if winter else LINE),.55);c.set_line_width(3);c.stroke();return out(s)
PA,PW=paper(),paper(True)
# ---------- drawing tools
def ln(c,p,col=LINE,w=4,a=1,dash=None,close=False,fill=None):
    c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    if close:c.close_path()
    if fill:c.set_source_rgba(*fill);c.fill_preserve()
    c.set_dash(dash or []);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*col,a);c.set_line_width(w);c.stroke();c.set_dash([])
def arrow(c,x0,y0,x1,y1,col=LINE,w=5,h=20,a=1):
    q=math.atan2(y1-y0,x1-x0);ln(c,[(x0,y0),(x1-h*.7*math.cos(q),y1-h*.7*math.sin(q))],col,w,a)
    c.move_to(x1,y1)
    for d in(2.65,-2.65):c.line_to(x1+h*math.cos(q+d),y1+h*math.sin(q+d))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def dim(c,x,y0,y1,s,col=LINE,z=56,side=1,f=SB,tx=22):
    """vertical dimension line with text beside it"""
    if abs(y1-y0)<44:return
    for y,o in((y0,y1),(y1,y0)):ln(c,[(x-18,y),(x+18,y)],col,4)
    m=(y0+y1)/2;arrow(c,x,m,x,y0,col,4);arrow(c,x,m,x,y1,col,4)
    if s:text(c,s,x+side*tx,m+z*.35,z,col,SB,0 if side>0 else 1,stroke=14,sc=DK)
def hatch(c,p,a=.5,fill=(.05,.20,.35,1),full=False):
    """ground cut: filled polygon with 45 degree section lines"""
    xs=[q[0] for q in p];ys=[q[1] for q in p];c.save();c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.close_path();c.set_source_rgba(*fill);c.fill_preserve();c.clip()
    y0,y1=(min(ys),max(ys)) if full else (max(-200,min(ys)),min(H+200,max(ys)));h=y1-y0
    for k in range(int((min(xs)-h)//26),int(max(xs)//26)+2):c.move_to(k*26,y1);c.line_to(k*26+h,y0)
    c.set_source_rgba(*LINE,a*.55);c.set_line_width(2);c.stroke();c.restore()
def water(c,x0,x1,y,yb,t,a=.5,col=CY,amp=4,ice=0):
    if yb-y<2:return
    n=max(2,int((x1-x0)/12));c.move_to(x0,yb);P=[(x0+(x1-x0)*i/n,y+(1-ice)*amp*math.sin((x0+(x1-x0)*i/n)/38+t*4)) for i in range(n+1)]
    for q in P:c.line_to(*q)
    c.line_to(x1,yb);c.close_path();g=C.LinearGradient(0,y,0,yb);g.add_color_stop_rgba(0,*col,min(1,a+.25));g.add_color_stop_rgba(1,*col,a*.55);c.set_source(g);c.fill();ln(c,P,WH if not ice else (1,1,1),5)
def ship(c,x,y,s,t=0,flip=False,bob=1,ol=DK):
    """side view of a bulk carrier, bow to the right, x = centre, y = waterline, length about 300*s"""
    c.save();c.translate(x,y+bob*2.5*math.sin(t*3));c.rotate(bob*.008*math.sin(t*2.3));c.scale(-s if flip else s,s)
    def P(p,col,w=5):ln(c,p,ol,w,close=True,fill=(*col,1))
    P([(-150,-34),(-150,-2),(-136,24),(118,24),(134,4),(156,-40),(120,-34)],OR)
    c.save();c.move_to(-146,8);c.line_to(131,8);c.line_to(118,22);c.line_to(-136,22);c.close_path();c.set_source_rgba(.62,.16,.12,1);c.fill();c.restore()
    for k in range(4):P([(-78+k*46,-34),(-78+k*46,-46),(-44+k*46,-46),(-44+k*46,-34)],(.88,.93,.97),4)
    for k in(0,2):ln(c,[(-38+k*46,-46),(-38+k*46,-92)],ol,9);ln(c,[(-38+k*46,-46),(-38+k*46,-92)],YE,5);ln(c,[(-38+k*46,-88),(-2+k*46,-66)],YE,4)
    P([(-142,-34),(-142,-92),(-92,-92),(-92,-34)],WH);P([(-134,-92),(-134,-116),(-114,-116),(-114,-92)],OR,4);P([(-108,-92),(-108,-106),(-86,-106),(-86,-92)],WH,4)
    for j in range(2):
        for i in range(4):c.rectangle(-137+i*11,-84+j*20,6,8)
    c.set_source_rgba(*DK,1);c.fill();c.restore()
def tag(c,s,x,y,z=40,col=DK,bg=LINE,u=1,al=.5):
    if u<=0:return
    w=width(c,s,z,SB)+34;q=back(u);c.save();c.translate(x-(al-.5)*w,y);c.scale(q,q);rr(c,-w/2,-z*.72,w,z*1.36,7);c.set_source_rgba(*bg,1);c.fill();text(c,s,0,z*.33,z,col,SB);c.restore()
def head(c,s,sub,t,t0,col=WH,z=132,ink=None):
    """sheet title, wiped in like a pen stroke"""
    m=min(z,z*960/width(c,s,z,SB));u=ez(t,t0,t0+.28) if t0>0 else 1
    c.save();c.rectangle(0,120,60+1020*u,330);c.clip();text(c,s,60,310,m,col,SB,0,stroke=16,sc=ink or DK)
    if sub:text(c,sub,64,372,42,(ink and (.08,.27,.46)) or LINE,MO,0)
    c.restore()
def gauge(c,h,winter=False):
    """elevation meter that runs through the whole film"""
    x=72;y0,y1=1330,470;col=(.08,.27,.46) if winter else LINE;Y=lambda v:y0+(y1-y0)*v/600
    ln(c,[(x,y0),(x,y1)],col,5)
    for v in range(0,601,50):ln(c,[(x,Y(v)),(x+(30 if v%100==0 else 15),Y(v))],col,4 if v%100==0 else 3)
    for v in(0,200,400,600):text(c,str(v),x+38,Y(v)+9,28,col,MO,0)
    y=Y(min(605,h));c.rectangle(x-7,y,14,y0-y);c.set_source_rgba(*(CY if not winter else (.2,.55,.8)),1);c.fill()
    c.move_to(x+10,y);c.line_to(x+34,y-24);c.line_to(x+150,y-24);c.line_to(x+150,y+24);c.line_to(x+34,y+24);c.close_path();c.set_source_rgba(*OR,1);c.fill();text(c,f'{h:.0f} FT',x+92,y+14,40,WH,SB)
def caps(c,t):
    cur=None
    for r in T:
        for q,s in r['cap']:
            if q<=t<=r['e']+.15:cur=(q,s)
    if not cur:return
    q,s=cur;z=66;w=width(c,s,z,SB)+60;u=.92+.08*back((t-q)/.12)
    c.save();c.translate(540,1440);c.scale(u,u);c.rectangle(-w/2,-58,w,94);c.set_source_rgba(*YE,1);c.fill();text(c,s,0,16,z,DK,SB);c.restore()
def shade(c,g=True):
    k=C.LinearGradient(0,0,0,470);k.add_color_stop_rgba(0,*DK,.92);k.add_color_stop_rgba(.8,*DK,.80);k.add_color_stop_rgba(1,*DK,0);c.rectangle(0,0,W,470);c.set_source(k);c.fill()
    if g:rr(c,40,440,200,920,16);c.set_source_rgba(*DK,.72);c.fill()
def note(c,s,winter=False):text(c,s,1040,1530,26,(.08,.27,.46) if winter else LINE,MO,1,a=.85)
# ---------- 0 hook: water column beside the Washington Monument
def s0(c,t):
    G=1330;k=1.31;Y=lambda f:G-f*k;h=lerp(95,601,seg(t,.05,3.75)**1.15);x0,x1=250,640
    hatch(c,[(28,G),(1052,G),(1052,1540),(28,1540)])
    m=805;hw=27.5*k*.9;tw=17*k*.9
    ln(c,[(m-hw,G),(m-tw,Y(500)),(m,Y(555)),(m+tw,Y(500)),(m+hw,G)],LINE,5,close=True,fill=(.55,.70,.84,.55));ln(c,[(m-tw,Y(500)),(m+tw,Y(500))],LINE,4);ln(c,[(m,Y(500)),(m,Y(555))],LINE,3)
    for q in range(50,500,50):ln(c,[(m-hw+(hw-tw)*q/500,Y(q)),(m+hw-(hw-tw)*q/500,Y(q))],LINE,2,.45)
    for x in(x0-14,x1+14):ln(c,[(x,G),(x,Y(640))],LINE,12)
    water(c,x0-8,x1+8,Y(h),G,t)
    for q in range(12):
        r=np.random.default_rng(q);xx=r.uniform(x0+20,x1-20);p=(r.uniform()+t*.55)%1;yy=G-p*(G-Y(h)-30);c.arc(xx,yy,r.uniform(4,9),0,7);c.set_source_rgba(1,1,1,.5);c.set_line_width(3);c.stroke()
    ship(c,(x0+x1)/2,Y(h)-20,1.12,t)
    dim(c,915,Y(0),Y(555),None);tag(c,'555 FT',958,Y(290),44)
    if h>555:
        u=seg(h,555,570);ln(c,[(x1+20,Y(555)),(1040,Y(555))],YE,5,dash=[16,12]);tag(c,'HIGHER!',905,Y(555)-52,58,DK,YE,u)
    gauge(c,h);head(c,'A SHIP THAT CLIMBS','WASHINGTON MONUMENT, FOR SCALE',t,0);note(c,'ship not to scale')
# ---------- 1 route map
WO=[(np.array(r[0])) for f in json.load(open('world.json'))['features'] if f['properties']['name'] in('Canada','United States of America') for r in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']])]
WO=[p for p in WO if p[:,0].max()>-130 and p[:,0].min()<-45 and p[:,1].max()>25 and p[:,1].min()<62 and len(p)>12]
ST=[np.array(r[0]) for f in json.load(open('states.json'))['features'] for r in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']])]
ST=[p[::3] for p in ST if len(p)>40 and p[:,0].min()>-105]
GL={k:[np.array(r) for r in v] for k,v in json.load(open('greatlakes.json')).items()}
RO=np.array([(-55.5,46.2),(-59.7,47.5),(-62,48.4),(-64.3,49.35),(-67,49.2),(-69.3,48.2),(-71.0,46.9),(-72.5,46.35),(-73.5,45.5),(-74.7,45.0),(-76.3,44.15),(-77.6,43.6),(-79.22,43.27),(-79.24,42.87),(-81,42.3),(-82.4,41.85),(-83.12,42.05),(-82.9,42.38),(-82.5,42.6),(-82.42,43.05),(-82.2,44),(-83,45.3),(-83.75,45.95),(-84.35,46.5),(-85.0,46.65),(-86.5,47.2),(-87.7,47.62),(-89.5,47.35),(-92.05,46.75)])
def merc(p):p=np.asarray(p,float);return np.stack([np.radians(p[...,0]),-np.log(np.tan(np.pi/4+np.radians(p[...,1])/2))],-1)
CUM=np.r_[0,np.cumsum(np.hypot(*np.diff(merc(RO),axis=0).T))];CUM/=CUM[-1]
def along(u):return np.array([np.interp(u,CUM,RO[:,0]),np.interp(u,CUM,RO[:,1])])
def poly(c,p):
    c.move_to(*p[0])
    for q in p[1:]:c.line_to(*q)
    c.close_path()
def s1(c,t):
    a=L[1]-.12;u=ez(t,a+.1,E[1]-.45);zo=ez(t,E[1]-1.15,E[1]-.1);pos=along(u)
    ctr=merc(pos)*(1-zo)+merc((-74.5,46.3))*zo;sc=lerp(3100,1440,zo)
    X=lambda p:(merc(p)-ctr)*sc+np.array([560,870])
    c.set_source_rgba(.10,.42,.62,.55);c.paint()
    for p in WO:
        q=X(p)
        if q[:,0].max()<-50 or q[:,0].min()>1130 or q[:,1].max()<-50 or q[:,1].min()>1970:continue
        poly(c,q);c.set_source_rgba(.055,.215,.36,1);c.fill_preserve();c.set_source_rgba(*LINE,1);c.set_line_width(4);c.stroke()
    for p in ST:
        q=X(p);poly(c,q);c.set_source_rgba(*GRID,.5);c.set_line_width(2);c.stroke()
    for v in GL.values():poly(c,X(v[0]));c.set_source_rgba(.13,.50,.70,1);c.fill_preserve();c.set_source_rgba(*LINE,1);c.set_line_width(3);c.stroke()
    q=[tuple(x) for x in X(np.array([along(x) for x in np.linspace(0,1,160)]))];n=max(2,int(160*u))
    ln(c,q,LINE,4,.5,dash=[4,14]);ln(c,q[:n],DK,17);ln(c,q[:n],OR,10)
    x,y=X(pos);c.arc(x,y,30+8*math.sin(t*9),0,7);c.set_source_rgba(*OR,.3);c.fill()
    ship(c,x,y-4,.62,t,flip=True)
    for s,lo,la,dx,dy,k in(('ATLANTIC',-57.5,45.2,0,30,0),('MONTREAL',-73.5,45.5,20,100,.55),('DULUTH',-92.05,46.75,60,86,.93)):
        x,y=X((lo,la))
        if u>=k:
            if k:c.arc(x,y,11,0,7);c.set_source_rgba(*YE,1);c.fill()
            tag(c,s,max(115,x+dx),y+dy,40,DK,YE if s=='DULUTH' else LINE,1 if not k else seg(u,k,k+.05))
    shade(c,False);head(c,'2,342 MILES','ATLANTIC OCEAN TO DULUTH, MINN.',t,a)
# ---------- 2 elevation profile
def s2(c,t):
    a=L[2];G=1300;k=1.22;Y=lambda f:G-f*k
    S=[('OCEAN',0,235,365),('ONTARIO',243,365,560),('ERIE',569,560,715),('HURON',577,715,850),('SUPERIOR',601,850,1052)]
    g=[ez(t,a+.05+i*.2,a+.5+i*.2) for i in range(5)];hs=[f*q for (_,f,_,_),q in zip(S,g)]
    hs=[max(hs[:i+1]) for i in range(5)]
    P=[(235,1400)]
    for (n,f,x0,x1),h in zip(S,hs):P+=[(x0,Y(h)+46),(x1,Y(h)+46)]
    hatch(c,P+[(1052,1400)]);ln(c,P[1:],LINE,5)
    for i,((n,f,x0,x1),h) in enumerate(zip(S,hs)):
        water(c,x0,x1,Y(h),Y(h)+46,t,.75,YE if 0 else CY)
    for i,(n,f,dy) in enumerate((('OCEAN',0,60),('ONTARIO',243,-40),('ERIE',569,-46),('HURON',577,-128),('SUPERIOR',601,-46))):
        x0,x1=S[i][2:];xm=(x0+x1)/2;h=hs[i]
        if g[i]<.5:continue
        if n=='HURON':ln(c,[(xm,Y(h)-8),(xm,Y(h)-100)],LINE,3)
        if n=='OCEAN':tag(c,n,xm-10,Y(h)-116,34)
        else:tag(c,n,xm-(12 if n=='SUPERIOR' else 0),Y(h)+dy,34,DK,YE if n=='SUPERIOR' else LINE,seg(g[i],.5,1))
    ship(c,302,Y(0)-6,.4,t)
    q=ez(t,wd(2,'six')-.1,wd(2,'six')+.6)
    ln(c,[(365,Y(0)),(1040,Y(0))],YE,4,q,dash=[14,12])
    dim(c,960,Y(0)-4,lerp(Y(0)-50,Y(601)+56,q),None,YE)
    if q>.3:tag(c,'600 FT',940,Y(270),76,DK,YE,seg(q,.3,.8))
    gauge(c,lerp(0,600,q) if q>0 else 0);head(c,'THE PROBLEM','SIDE VIEW, HEIGHTS TO SCALE',t,a);note(c,'widths not to scale')
# ---------- 3 the wall becomes stairs
def s3(c,t):
    a=L[3];N=5;G=1270;tp=640;x0=430;q=ez(t,wd(3,'takes')-.15,wd(3,'stairs')+.25)
    P=[(200,1400),(200,G),(x0,G)];st=[]
    for i in range(N):
        xa=lerp(x0,x0+i*118,q);y=lerp(tp,G-(i+1)*(G-tp)/N,q);P+=[(xa,P[-1][1]),(xa,y)];st.append((xa,y))
    P+=[(1052,tp),(1052,1400)];hatch(c,P);ln(c,P[1:-1],LINE,6)
    water(c,200,x0,G-58,G,t,.7)
    for i,(x,y) in enumerate(st):
        xe=st[i+1][0] if i<N-1 else 1052
        if xe-x>20 or i==N-1:water(c,x+4,xe,y-50,y,t+i,.7*max(q,.0 if i<N-1 else 1))
        g=seg(t,wd(3,'called')+i*.07,wd(3,'called')+.2+i*.07)
        if g>0:ln(c,[(x+3,y),(x+3,y-96*back(g))],YE,13)
    hp=seg(t,wd(3,'stairs')+.3,E[3]+.15);x,y=310,G-64
    if hp>0:
        k=min(1.999,hp*2);i=int(k);f=ease(k-i);pts=[(310,G-64),(x0+62,st[0][1]-56),(x0+180,st[1][1]-56)];x,y=[lerp(pts[i][j],pts[i+1][j],f) for j in(0,1)];y-=70*math.sin(math.pi*f)
    ship(c,x,y,lerp(.62,.42,seg(hp,0,.4)),t)
    if t>wd(3,'called'):tag(c,'LOCKS',860,560,84,DK,YE,seg(t,wd(3,'locks')-.25,wd(3,'locks')))
    gauge(c,20+30*ease(hp));head(c,'TAKE THE STAIRS','CONCEPT SKETCH',t,a);note(c,'not to scale')
# ---------- 4 one lock, cut open
def lock(c,t,lv,lo,hi,gl,gu,flow,ice=0,sx=0,s=1.05):
    """x: low water | gate 360 | chamber | gate 850 | high water. gl, gu = 1 closed, 0 open"""
    F=1190;a,b=330,850
    hatch(c,[(28,F),(b,F),(b,hi+150),(1052,hi+150),(1052,1400),(28,1400)],fill=(.70,.80,.88,1) if ice else (.05,.20,.35,1))
    ln(c,[(28,F),(b,F),(b,hi+150),(1052,hi+150)],LINE,6)
    # culvert from the high side into the chamber floor
    P=[(950,hi+150),(950,F+66),(560,F+66),(560,F)];ln(c,P,LINE,64);ln(c,P,(.12,.42,.62) if not ice else (.6,.78,.9),52)
    water(c,28,a,lo,F,t,.5,ice=ice);water(c,a,b,lv,F,t+1,.6,ice=ice);water(c,b,1052,hi,hi+150,t+2,.6,ice=ice)
    if flow>0:
        for k in range(7):
            p=(k/7+t*.9)%1;L_=[(950,hi+120),(950,F+66),(560,F+66),(560,F-60)];d=np.cumsum([0]+[math.dist(L_[i],L_[i+1]) for i in range(3)]);v=p*d[-1];i=min(2,int(np.searchsorted(d,v,'right'))-1);f=(v-d[i])/(d[i+1]-d[i]);x,y=lerp(L_[i][0],L_[i+1][0],f),lerp(L_[i][1],L_[i+1][1],f);q=math.atan2(L_[i+1][1]-L_[i][1],L_[i+1][0]-L_[i][0])
            arrow(c,x-20*math.cos(q),y-20*math.sin(q),x+20*math.cos(q),y+20*math.sin(q),WH,9,26,flow)
        for k in range(16):
            r=np.random.default_rng(k);p=(r.uniform()+t*1.3)%1;c.arc(560+r.uniform(-130,130)*(.3+p),F-p*(F-lv),r.uniform(4,11),0,7);c.set_source_rgba(1,1,1,.6*flow*(1-p*.6));c.fill()
    ship(c,sx,(lv if a-60<sx<b else(lo if sx<a else hi))-20*s,s,t,bob=1-ice)
    top=hi-64
    for x,g in((a,gl),(b,gu)):
        ln(c,[(x,F if x==a else hi+150),(x,top)],LINE,3,.6,dash=[8,10])
        yb=F if x==a else hi+150;ln(c,[(x,yb),(x,lerp(yb-14,top,g))],DK,28);ln(c,[(x,yb),(x,lerp(yb-14,top,g))],YE,20)
def s4(c,t):
    a=L[4];lo,hi=1040,760;gl=ez(t,a+.05,a+.85);fl=ez(t,wd(4,'pours')-.35,wd(4,'floats')+.3);gu=1-ez(t,wd(4,'floats')+.3,E[4]+.1)
    lv=lerp(lo,hi,fl);sx=590+70*ez(t,E[4]-.2,E[4]+.3)-120*(1-ez(t,a-.2,a+.4))
    flow=min(seg(t,wd(4,'water')-.1,wd(4,'water')+.15),1-seg(t,wd(4,'floats')+.2,wd(4,'floats')+.45))
    lock(c,t,lv,lo,hi,gl,gu,flow,sx=sx,s=1.4)
    if t<wd(4,'pours'):tag(c,'GATE',330,650,50,DK,YE,seg(t,a+.2,a+.4))
    if fl>.05:arrow(c,745,lo-6,745,min(lo-60,lv+10),YE,9,34);tag(c,'UP',790,(lo+lv)/2+20,56,DK,YE,seg(fl,.2,.4))
    head(c,'INSIDE A LOCK','CUTAWAY, WATER LEVELS EXAGGERATED',t,a);note(c,'simplified drawing')
# ---------- 5 seven locks
def s5(c,t):
    a=L[5];n=7;u=seg(t,a+.05,wd(5,'lake'));k=u*n;i=min(6,int(k));f=ease(min(1,(k-i)*1.15));pos=min(n,i+f) if u<1 else n
    dx,dy=250,118;cx=pos*dx;cy=-pos*dy;zo=lerp(1,.74,ez(t,a+1.0,E[5]))
    c.save();c.translate(560,960);c.scale(zo,zo);c.translate(-cx,-cy)
    P=[(-900,900),(-900,60)]
    for j in range(n+1):
        x=-125+j*dx;P+=[(x,-j*dy+dy+60 if j else 60),(x,-j*dy+60)]
    P+=[(4200,-n*dy+60),(4200,900)];hatch(c,P,full=True);ln(c,P[1:-1],LINE,6)
    for j in range(n+1):
        x=-125+j*dx;xe=x+dx if j<n else 4200
        if j==0:x=-900
        water(c,x,xe,-j*dy+0,-j*dy+60,t+j,.7)
        if j:
            on=pos>=j-.45;ln(c,[(x,-j*dy+60),(x,-j*dy-52)],YE if on else LINE,14)
            tag(c,str(j),x,-j*dy-100,62,DK,YE if on else LINE,1)
    ship(c,cx,cy-12,.7,t);c.restore()
    if t>wd(5,'lake')-.1:tag(c,'LAKE ONTARIO',700,600,74,DK,YE,seg(t,wd(5,'lake')-.1,wd(5,'lake')+.15))
    shade(c);gauge(c,lerp(20,243,pos/n));head(c,'LOCKS 1 TO 7','MONTREAL TO LAKE ONTARIO',t,a);note(c,'steps not to scale')
# ---------- 6 Niagara
def s6(c,t):
    a=L[6];w0=wd(6,'niagara')-.1;B=1230;tp=690;xc=690
    hatch(c,[(28,1400),(28,B),(xc-30,B),(xc-18,B-160),(xc-44,B-250),(xc-10,tp+70),(xc+6,tp+34),(1052,tp+44),(1052,1400)]);ln(c,[(28,B),(xc-30,B),(xc-18,B-160),(xc-44,B-250),(xc-10,tp+70),(xc+6,tp+34),(1052,tp+44)],LINE,6)
    water(c,28,xc-20,B-110,B,t,.6,amp=8);water(c,xc-14,1052,tp,tp+42,t*1.6,.75)
    c.move_to(xc+30,tp);c.curve_to(xc-40,tp,xc-78,tp+60,xc-88,B-100);c.line_to(xc-22,B-100);c.curve_to(xc-26,tp+150,xc-20,tp+60,xc+30,tp+40);c.close_path();c.set_source_rgba(*CY,.85);c.fill()
    for k in range(34):
        r=np.random.default_rng(k);p=(r.uniform()+t*r.uniform(1.1,1.6))%1;x=xc-28-52*p**.5+r.uniform(-14,16);y=tp+20+p*p*(B-130-tp);ln(c,[(x,y),(x-3,y+26+44*p)],WH,4,.8)
    for k in range(26):
        r=np.random.default_rng(100+k);p=(r.uniform()+t*.7)%1;c.arc(xc-60+r.uniform(-130,60)*p,B-105-p*150*r.uniform(.3,1),12+34*p,0,7);c.set_source_rgba(1,1,1,.30*(1-p));c.fill()
    go=ez(t,a-.1,wd(6,'wall'));sh=6*math.sin(t*60)*max(0,1-abs(t-wd(6,'wall')-.05)*5);ship(c,lerp(170,378,go)+sh,B-128,1.02,t)
    if t>wd(6,'wall'):tag(c,'!',540,B-330,92,WH,RED,seg(t,wd(6,'wall'),wd(6,'wall')+.18))
    dim(c,880,B-110,tp+4,None);tag(c,'167 FT DROP',870,965,56,DK,YE,seg(t,w0+.3,w0+.5))
    gauge(c,243);head(c,'NIAGARA FALLS' if t>=w0 else 'DEAD END','SIDE VIEW, SIMPLIFIED',t,w0 if t>=w0 else a)
# ---------- 7 around it
WC=np.array([(-79.17,43.33),(-79.205,43.27),(-79.218,43.235),(-79.21,43.19),(-79.196,43.155),(-79.19,43.13),(-79.205,43.10),(-79.215,43.05),(-79.19,43.0),(-79.215,42.95),(-79.243,42.90),(-79.248,42.86),(-79.22,42.80)])
LK=[43.222,43.19,43.157,43.137,43.13,43.123,43.11,42.90]
def wx(la):return np.interp(-la,-WC[:,1],WC[:,0])
def s7(c,t):
    a=L[7]-.12;u=ez(t,a+.1,E[7]-.2);S=88000;ct=merc((-79.115,43.055))
    X=lambda p:(merc(p)-ct)*S+np.array([668,985])
    c.set_source_rgba(.055,.215,.36,1);c.paint()
    c.set_source_rgba(*GRID,.12);c.set_line_width(1.5)
    for k in range(0,W,40):c.move_to(k,0);c.line_to(k,H)
    for k in range(0,H,40):c.move_to(0,k);c.line_to(W,k)
    c.stroke()
    ln(c,[tuple(q) for q in X([(-79.071,43.088),(-79.06,43.11),(-79.052,43.14),(-79.045,43.165),(-79.05,43.20),(-79.065,43.235),(-79.07,43.275)])],LINE,26);ln(c,[tuple(q) for q in X([(-79.071,43.088),(-79.06,43.11),(-79.052,43.14),(-79.045,43.165),(-79.05,43.20),(-79.065,43.235),(-79.07,43.275)])],(.13,.50,.70),19)
    for n in('Lake Erie','Lake Ontario'):poly(c,X(GL[n][0]));c.set_source_rgba(.13,.50,.70,1);c.fill_preserve();c.set_source_rgba(*LINE,1);c.set_line_width(5);c.stroke()
    la=lerp(43.30,42.873,u);full=[tuple(q) for q in X([(wx(v),v) for v in np.linspace(43.30,42.873,120)])];ln(c,full,LINE,5,.8,dash=[5,13]);n=max(2,int(120*u));ln(c,full[:n],DK,24);ln(c,full[:n],OR,15)
    x,y=X((-79.071,43.088));tag(c,'FALLS',x+128,y-20,44,WH,RED,1)
    for k in range(3):c.arc(x,y,16+((t*1.4+k/3)%1)*38,0,7);c.set_source_rgba(1,.4,.4,1-((t*1.4+k/3)%1));c.set_line_width(5);c.stroke()
    c.arc(x,y,13,0,7);c.set_source_rgba(*RED,1);c.fill()
    cnt=0
    for j,v in enumerate(LK):
        x,y=X((wx(v),v));on=la<=v;cnt+=on;ln(c,[(x-34,y),(x+34,y)],DK,19);ln(c,[(x-32,y),(x+32,y)],YE if on else LINE,11)
    x,y=X((wx(la),la));c.save();c.translate(x,y);c.rotate(math.pi);top(c,.52);c.restore()
    if cnt:tag(c,f'{cnt} / 8 LOCKS',372,1000,50,DK,YE)
    text(c,'LAKE ONTARIO',368,560,44,WH,SX);text(c,'LAKE ERIE',640,1590,54,WH,SX)
    h=lerp(243,569,np.interp(la,LK[::-1],np.arange(8,0,-1)/8,left=1,right=0))
    if t>wd(7,'three')-.1:tag(c,'+326 FT',372,1105,72,DK,YE,seg(t,wd(7,'three')-.1,wd(7,'three')+.12))
    shade(c);gauge(c,h);head(c,'GO AROUND IT','WELLAND CANAL, ONTARIO, CANADA',t,a)
def top(c,s):
    """plan view of the ship, bow up"""
    c.save();c.scale(s,s);c.move_to(-44,150);c.line_to(-44,-90);c.curve_to(-42,-130,-18,-158,0,-168);c.curve_to(18,-158,42,-130,44,-90);c.line_to(44,150);c.close_path();c.set_source_rgba(*OR,1);c.fill_preserve();c.set_source_rgba(*DK,1);c.set_line_width(7);c.stroke()
    for k in range(4):ln(c,[(-28,-92+k*46),(28,-92+k*46),(28,-60+k*46),(-28,-60+k*46)],DK,4,close=True,fill=(.88,.93,.97,1))
    ln(c,[(-34,98),(34,98),(34,138),(-34,138)],DK,5,close=True,fill=(1,1,1,1));c.restore()
# ---------- 8 Soo Locks, seen from above
def s8(c,t):
    a=L[8];f=ez(t,a+.25,wd(8,'michigan')+.25);op=ez(t,wd(8,'michigan')+.3,wd(8,'and')+.1);go=ez(t,wd(8,'and')-.15,E[8]+.35)
    cam=go*560;c.save();c.translate(0,cam)
    x0,x1=395,765;yt,yb=640,1290;lowc,hic=np.array([.09,.36,.54]),np.array([.20,.66,.84])
    c.rectangle(28,-600,1024,2400);c.set_source_rgba(.055,.215,.36,1);c.fill()
    hatch(c,[(28,-60),(1052,-60),(1052,1800),(28,1800)],.45)
    def w_(p,col):poly(c,p);c.set_source_rgba(*col,1);c.fill()
    w_([(28,-700),(1052,-700),(1052,60),(x1,330),(x1,yt),(x0,yt),(x0,330),(28,60)],hic);w_([(x0,yt),(x1,yt),(x1,yb),(x0,yb)],lowc+(hic-lowc)*f);w_([(x0,yb),(x1,yb),(x1,1800),(x0,1800)],lowc)
    for k in range(46):
        r=np.random.default_rng(k);x=r.uniform(60,980);y=r.uniform(-640,30);l=r.uniform(20,60);x=min(x,1040-l);c.move_to(x,y);c.curve_to(x+l*.3,y-8+3*math.sin(t*3+k),x+l*.6,y+8,x+l,y);c.set_source_rgba(1,1,1,.5);c.set_line_width(4);c.stroke()
    ln(c,[(28,60),(x0,330),(x0,1800)],LINE,9);ln(c,[(1052,60),(x1,330),(x1,1800)],LINE,9)
    for y,o in((yt,op),(yb,0)): # mitre gates point toward the high water
        for s,x in((1,x0),(-1,x1)):
            q=-math.radians(lerp(20,86,o));e=(x+s*197*math.cos(q),y+197*math.sin(q));ln(c,[(x,y),e],DK,26);ln(c,[(x,y),e],YE,17)
    c.save();c.translate(580,lerp(985,150,go));top(c,1.75);c.restore()
    if f<1 and t>a+.2:
        for k in range(10):
            r=np.random.default_rng(k);p=(r.uniform()+t*1.2)%1;c.arc((x0+22 if k%2 else x1-22)+r.uniform(-8,8),yt+80+r.uniform(0,520),8+26*p,0,7);c.set_source_rgba(1,1,1,.7*(1-p));c.set_line_width(4);c.stroke()
    c.restore()
    if go<.3:tag(c,f'+{21*f:.0f} FT',910,960,72,DK,YE,1-seg(go,.1,.3))
    if t>wd(8,'lake')-.05:tag(c,'LAKE SUPERIOR',610,1190,84,DK,YE,seg(t,wd(8,'lake')-.05,wd(8,'lake')+.2))
    shade(c);gauge(c,lerp(580,601,f));head(c,'THE LAST LOCK','SOO LOCKS, MICHIGAN, FROM ABOVE',t,a)
# ---------- 9 sixteen steps, no pump
def s9(c,t):
    a=L[9];n=int(min(16,max(1,seg(t,a,a+.85)*16+1)));g0=wd(9,'gravity')-.1;x0,x1=215,1052;y0,y1=1330,700;dx=(x1-x0-150)/16.5;dy=(y0-y1)/16
    P=[(x0,1400),(x0,y0)]
    for j in range(1,17):x=x0+j*dx;P+=[(x,P[-1][1]),(x,y0-j*dy)]
    P+=[(x1,y1),(x1,1400)];hatch(c,P);ln(c,P[1:-1],LINE,5)
    fr=(t-g0)*13
    for j in range(17):
        x=x0+j*dx;y=y0-j*dy;d=16-j
        if d<=fr or j==16:water(c,x+3,(x+dx-1 if j<16 else x1),y-24,y,t+j,.85,amp=2)
        if j and 17-j<=fr:
            ln(c,[(x+2,y-20),(x-7,y-4),(x-8,y+dy-20)],CY,9);p=(t*2.4+j*.37)%1;ln(c,[(x-8,y+p*(dy-30)),(x-8,y+p*(dy-30)+9)],WH,5)
        if 1<=j<=n:text(c,str(j),x+(dx*.5 if j<16 else 40),y-(34 if d<=fr else 12)+(52 if j==16 else 0),32,YE,SB)
    ship(c,x1-98,y1-34,.58,t)
    ps=wd(9,'single')-.55;pu=seg(t,ps,ps+.2);fade=1-seg(t,g0-.05,g0+.12)
    if pu>0 and fade>0:
        c.save();c.translate(490,720);q=back(pu)*lerp(.6,1,fade);c.scale(q,q);c.push_group()
        ln(c,[(-230,0),(230,0)],LINE,16);c.arc(0,0,120,0,7);c.set_source_rgba(*DK,1);c.fill_preserve();c.set_source_rgba(*LINE,1);c.set_line_width(10);c.stroke();ln(c,[(-60,-104),(120,0),(-60,104)],LINE,9,close=True,fill=(*GRID,.4));text(c,'PUMP',0,190,58,LINE,SB)
        k=ez(t,wd(9,'pump')-.05,wd(9,'pump')+.18)
        if k>0:ln(c,[(-150,-150),(-150+300*k,-150+300*k)],RED,28);k2=ez(t,wd(9,'pump')+.1,wd(9,'pump')+.3);k2 and ln(c,[(150,-150),(150-300*k2,-150+300*k2)],RED,28)
        c.pop_group_to_source();c.paint_with_alpha(fade);c.restore()
    if t>g0:
        u=seg(t,g0,g0+.2);tag(c,'GRAVITY',470,640,96,DK,YE,u);arrow(c,470,740,470,740+190*ez(t,g0+.1,g0+.5)+20*math.sin(t*7)+10,YE,22,64)
    gauge(c,601);head(c,f'{n} STEPS','7 + 8 + 1 LOCKS, OCEAN TO SUPERIOR',t,a);note(c,'steps not to scale')
# ---------- 10 winter
def s10(c,t):
    a=L[10];fz=ez(t,a,a+.9)
    lock(c,t*(1-fz)+a*fz,930,1040,760,1,1,0,ice=fz,sx=590,s=1.35)
    for x,y,n in((330,696,7),(850,696,7)):
        for k in range(n):
            l=(18+16*((k*7)%5))*fz;xx=x-12+k*4;c.move_to(xx-3,y+20);c.line_to(xx,y+20+l);c.line_to(xx+3,y+20);c.set_source_rgba(1,1,1,.95);c.fill()
    for x,w,y in((330,40,696),(850,40,696)):c.save();c.translate(x,y);c.scale(w,22*fz+.1);c.arc(0,0,1,math.pi,0);c.restore();c.set_source_rgba(1,1,1,1);c.fill()
    for x0,x1,y in((30,316,1040),(346,836,930),(866,1050,760)):
        for k in range(int((x1-x0)/46)):
            r=np.random.default_rng(int(x0)+k);x=x0+20+k*46;ln(c,[(x,y+8),(x+r.uniform(-16,16),y+30),(x+r.uniform(-26,26),y+54)],WH,3,.9*fz)
    for k in range(90):
        r=np.random.default_rng(k);v=r.uniform(120,260);y=(r.uniform(0,H)+t*v)%H;x=(r.uniform(0,W)+40*math.sin(t*1.2+k))%W;c.arc(x,y,r.uniform(4,10),0,7);c.set_source_rgba(1,1,1,.95);c.fill_preserve();c.set_source_rgba(.45,.65,.82,.5);c.set_line_width(1.5);c.stroke()
    s0_=wd(10,'closes')-.05;u=seg(t,s0_,s0_+.16)
    if u>0:
        c.save();c.translate(590,610);c.rotate(-.10);q=lerp(2.1,1,ease(u));c.scale(q,q);c.push_group();rr(c,-330,-105,660,190,14);c.set_source_rgba(.95,.98,1,.92);c.fill_preserve();c.set_source_rgba(.80,.12,.14,1);c.set_line_width(15);c.stroke();text(c,'CLOSED',0,52,176,(.80,.12,.14),'Saira Stencil One');c.pop_group_to_source();c.paint_with_alpha(min(1,u*2));c.restore()
    p=ez(t,wd(10,'until')-.3,E[10]+.25)
    if t>wd(10,'until')-.35:
        for i,m in enumerate(('JAN','FEB','MAR')):
            x=300+i*240;rr(c,x-6,1235,232,86,8);c.set_source_rgba(1,1,1,1);c.fill();f=min(1,max(0,p*2.72-i))
            c.save();rr(c,x-6,1235,232,86,8);c.clip();c.rectangle(x-6,1235,232*f,86);c.set_source_rgba(.45,.74,.92,1);c.fill();c.restore()
            if i==2 and p>.9:c.rectangle(x-6+232*.72,1235,232*.28,86);c.set_source_rgba(.42,.78,.42,1);c.fill()
            rr(c,x-6,1235,232,86,8);c.set_source_rgba(.08,.27,.46,1);c.set_line_width(5);c.stroke();text(c,m,x+110,1298,56,DK,SB)
    gauge(c,601,True);head(c,'EVERY WINTER','GATES SHUT FOR REPAIRS AND ICE',t,a,DK,ink=(.93,.97,1));note(c,'dates vary by lock and year',True)
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];CUT=[0]+[x-.12 for x in L[1:]]
def frame(t):
    global LINE
    i=max(k for k in range(11) if t>=CUT[k]);w=i==10
    LINE=(.10,.30,.50) if w else (.80,.91,1)
    s,c=surf(PW if w else PA);SC[i](c,t)
    if i and t<CUT[i]+.2: # a scan line sweeps each new sheet in
        u=ease((t-CUT[i])/.2);LINE=(.80,.91,1) if i-1!=10 else LINE;s2_,c2=surf(PA);SC[i-1](c2,CUT[i]-.01);x=W*u
        c.save();c.rectangle(x,0,W-x,H);c.clip();c.set_source_surface(s2_,0,0);c.paint();c.restore();c.rectangle(x-7,0,14,H);c.set_source_rgba(1,1,1,.95);c.fill()
    caps(c,t);return out(s)
def mus(p):subprocess.run([sys.executable,'stairs_audio.py',p,str(DUR)],check=True)
if __name__=='__main__':print(DUR);main(frame,DUR,'stairs',mus)
