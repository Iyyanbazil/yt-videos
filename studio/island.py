"""Pheasant Island, the island that switches countries. Short: cut-paper top-down river scene, calendar, year wheel."""
from kit import *
T=json.load(open('island.json'));DUR=round(T[-1]['e']+.8,2);L=[r['t'] for r in T]
T[1]['cap']=[[T[1]['cap'][0][0],'And every'],[T[1]['w'][2][0],'August 1st,'],T[1]['cap'][2]]
cap=lambda i,s:next(q for q,x in T[i]['cap'] if s in x)
PAPER,INK,FB,FR_,SY,SR,WAT,LAND,LAND2=(.97,.94,.86),(.13,.12,.18),(.16,.32,.72),(.88,.22,.25),(1,.77,.15),(.80,.13,.16),(.36,.72,.78),(.62,.78,.44),(.50,.69,.38)
WHITE=(1,1,1);AB='Archivo Black'
GR=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*9
def smooth(c,p,close=True):
    n=len(p);g=lambda i:p[i%n] if close else p[min(n-1,max(0,i))];c.move_to(*p[0])
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if close:c.close_path()
def shadow(c,path,k=10):
    for i in range(4):c.save();c.translate(0,k*(i+1)/4);path();c.set_source_rgba(0,0,0,.09);c.fill();c.restore()
# ---- river scene, units are metres: island about 200 x 40, about 30 m to Spain and 45 m to France
R=np.random.default_rng(11)
ISL=[(-101,4),(-84,-10),(-50,-19),(-10,-21),(35,-20),(72,-14),(97,-3),(101,4),(82,13),(45,19),(0,21),(-45,20),(-82,14)]
xs=np.linspace(-420,420,29);NB=[(x,-66-6*math.sin(x/70)-4*math.sin(x/31)) for x in xs];SB=[(x,51+6*math.sin(x/64+1)+4*math.sin(x/27)) for x in xs]
TREES=[(R.uniform(-330,330),R.uniform(-300,-84),R.uniform(5,9)) for _ in range(120)]+[(R.uniform(-330,330),R.uniform(74,330),R.uniform(5,9)) for _ in range(120)]
IT=[(x,y,r) for x,y,r in [(R.uniform(-92,92),R.uniform(-13,13),R.uniform(4,7)) for _ in range(75)] if abs(x)/96+(abs(y)/19)**2<.95 and abs(x)>14]
HO=[(R.uniform(-300,300),R.choice([-1,1])*R.uniform(100,290),R.uniform(-.4,.4),R.uniform(10,16)) for _ in range(46)]
def river(c,t,s,cx=0,cy=0,sy=900,houses=True,names=1,old=False):
    c.save();c.translate(540,sy);c.scale(s,s);c.translate(-cx,-cy)
    c.set_source_rgb(*WAT);c.paint()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(60):
        r=np.random.default_rng(k);x=(r.uniform(-420,420)+t*9)%840-420;y=r.uniform(-62,48);l=r.uniform(8,22);c.move_to(x,y);c.curve_to(x+l*.3,y-2,x+l*.6,y+2,x+l,y);c.set_source_rgba(1,1,1,.45);c.set_line_width(1.3);c.stroke()
    for B,yy,col in((NB,-900,LAND),(SB,900,LAND)):
        def p():
            smooth(c,B,False);c.line_to(420,yy);c.line_to(-420,yy);c.close_path()
        shadow(c,p,5);p();c.set_source_rgb(*col);c.fill();smooth(c,B,False);c.set_source_rgb(*PAPER);c.set_line_width(4);c.stroke()
    if houses:
        for x,y,a,z in HO:
            c.save();c.translate(x,y);c.rotate(a);c.rectangle(-z/2+1.5,-z*.35+2.5,z,z*.7);c.set_source_rgba(0,0,0,.2);c.fill();c.rectangle(-z/2,-z*.35,z,z*.7);c.set_source_rgb(.93,.90,.84);c.fill();c.rectangle(-z/2,-z*.35,z,z*.35);c.set_source_rgb(.82,.42,.30);c.fill();c.restore()
    for x,y,r in TREES:tree(c,x,y,r)
    f=lambda:smooth(c,ISL)
    shadow(c,f,6);f();c.set_source_rgb(*PAPER);c.fill_preserve();c.set_line_width(5);c.set_source_rgb(*PAPER);c.stroke();f();c.set_source_rgb(.68,.84,.45);c.fill()
    for x,y,r in sorted(IT,key=lambda q:q[1]):tree(c,x,y,r)
    c.restore()
def tree(c,x,y,r):
    c.arc(x+1,y+2.2,r,0,7);c.set_source_rgba(0,0,0,.18);c.fill();c.arc(x,y,r,0,7);c.set_source_rgb(.24,.52,.32);c.fill();c.arc(x-r*.25,y-r*.3,r*.55,0,7);c.set_source_rgb(.34,.62,.38);c.fill()
def flag(c,x,y,w,who,t,a=1):
    """top-left corner x,y ; gently waving"""
    h=w*.66;n=24;wv=lambda u:math.sin(u*6-t*7)*h*.06*u
    if who=='F':
        S=[(0,1/3,FB),(1/3,2/3,WHITE),(2/3,1,FR_)]
        for u0,u1,col in S:
            U=np.linspace(u0,u1,9);c.move_to(x+U[0]*w,y+wv(U[0]))
            for u in U:c.line_to(x+u*w,y+wv(u))
            for u in U[::-1]:c.line_to(x+u*w,y+h+wv(u))
            c.close_path();c.set_source_rgba(*col,a);c.fill()
    else:
        for v0,v1,col in((0,.25,SR),(.25,.75,SY),(.75,1,SR)):
            U=np.linspace(0,1,n);c.move_to(x,y+v0*h)
            for u in U:c.line_to(x+u*w,y+v0*h+wv(u))
            for u in U[::-1]:c.line_to(x+u*w,y+v1*h+wv(u)+.6)
            c.close_path();c.set_source_rgba(*col,a);c.fill()
    U=np.linspace(0,1,n);c.move_to(x,y)
    for u in U:c.line_to(x+u*w,y+wv(u))
    for u in U[::-1]:c.line_to(x+u*w,y+h+wv(u))
    c.close_path();c.set_source_rgba(*INK,a);c.set_line_width(6);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def pole(c,x,y0,h,t,a,b,u,w=250):
    """pole with foot x,y0. flag a comes down, flag b goes up as u runs 0..1"""
    c.save();c.translate(x,y0);c.scale(1,.35);c.arc(6,10,46,0,7);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,col in((24,INK),(13,(.93,.90,.84))):c.move_to(x,y0);c.line_to(x,y0-h);c.set_source_rgb(*col);c.set_line_width(ww);c.stroke()
    c.arc(x,y0-h-8,17,0,7);c.set_source_rgb(*SY);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    top=y0-h+18;run=h-w*.66-40
    if u<.5:
        q=ease(u*2);flag(c,x+10,top+run*q,w,a,t,1-ease((u-.38)/.12))
    else:
        q=ease((u-.5)*2);flag(c,x+10,top+run*(1-q),w,b,t,ease((u-.5)/.12))
def tag(c,s,x,y,z,col,u=1,tc=INK,rot=0):
    if u<=0:return
    q=back(u);w=width(c,s,z,AB);c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q);p=lambda:c.rectangle(-w/2-24,-z*.75,w+48,z*1.45)
    shadow(c,p,12);p();c.set_source_rgb(*col);c.fill();text(c,s,0,z*.34,z,tc,AB);c.restore()
def head(c,s,y,z,u,col=INK,bg=PAPER,rot=-.02):
    if u<=0:return
    z=min(z,z*900/width(c,s,z));q=back(u);w=width(c,s,z);c.save();c.translate(540,y);c.rotate(rot);c.scale(q,q);p=lambda:c.rectangle(-w/2-34,-z*1.02,w+68,z*1.22)
    shadow(c,p,16);p();c.set_source_rgb(*bg);c.fill();text(c,s,0,-z*.0,z,col);c.restore()
def page(c,m,d,col,x,y,w,h,sq=1):
    c.save();c.translate(x,y);c.scale(1,max(.001,sq));c.rectangle(-w/2,0,w,h);c.set_source_rgb(*WHITE);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    c.rectangle(-w/2+3,3,w-6,h*.31);c.set_source_rgb(*col);c.fill();text(c,m,0,h*.235,min(h*.235,h*.235*(w-50)/width(c,m,h*.235,AB)),WHITE,AB);text(c,d,0,h*.89,h*.56,INK);c.restore()
def calendar(c,a,b,u,x=540,y=215,w=430,h=350):
    p=lambda:rr(c,x-w/2-14,y-20,w+28,h+36,14);shadow(c,p,20);p();c.set_source_rgb(*INK);c.fill()
    if u<.5:page(c,*b,x,y,w,h);page(c,*a,x,y,w,h,math.cos(u*math.pi))
    else:page(c,*b,x,y,w,h)
    for k in(-1,1):rr(c,x+k*w*.28-9,y-44,18,60,9);c.set_source_rgb(.85,.85,.88);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
JAN,FEB,JUL,AUG=('JANUARY','31',FB),('FEBRUARY','1',SR),('JULY','31',SR),('AUGUST','1',FB)
def names(c,sc,sy,u=1):
    tag(c,'FRANCE',190,sy-80*sc,54,FB,u,WHITE,-.03);tag(c,'SPAIN',900,min(1275,sy+66*sc),54,SY,u,INK,-.03)
# ---- Europe map
def merc(lo,la):return math.radians(lo),math.log(math.tan(math.pi/4+math.radians(la)/2))
WF=[]
for f in json.load(open('world.json'))['features']:
    g=f['geometry']
    if not g:continue
    for p in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        a=np.array(p[0],float)
        if a[:,0].max()>-25 and a[:,0].min()<40 and a[:,1].max()>25 and a[:,1].min()<65 and a[:,0].max()<100:WF.append((f['properties']['name'],np.array([merc(*q) for q in a])))
PX,PY=merc(-1.765,43.343)
def emap(c,t,u):
    c.set_source_rgb(*WAT);c.paint();z=math.exp(lerp(math.log(2100),math.log(60000),u**1.6));k=1-ease(u*1.2);cx=PX+.03*k;cy=PY+.02*k
    c.set_line_join(C.LINE_JOIN_ROUND)
    for sh in(1,0):
        for n,a in WF:
            c.move_to(540+(a[0,0]-cx)*z,880-(a[0,1]-cy)*z+sh*12)
            for q in a[1:]:c.line_to(540+(q[0]-cx)*z,880-(q[1]-cy)*z+sh*12)
            c.close_path()
            if sh:c.set_source_rgba(0,0,0,.2);c.fill()
            else:c.set_source_rgb(*(FB if n=='France' else SY if n=='Spain' else (.90,.86,.76)));c.fill_preserve();c.set_source_rgb(*PAPER);c.set_line_width(5);c.stroke()
    x=540+(PX-cx)*z;y=880-(PY-cy)*z
    if u<.5:
        a=1-ease(u*2.2)
        for s,lo,la,col in(('FRANCE',2.4,46.8,WHITE),('SPAIN',-3.6,40.0,INK)):q=merc(lo,la);text(c,s,540+(q[0]-cx)*z,880-(q[1]-cy)*z,84,col,a=a)
    b=back((t-L[2]-.15)/.25)
    if b>0:
        c.save();c.translate(x,y);c.scale(b,b);c.move_to(0,0);c.curve_to(-20,-50,-58,-70,-58,-118);c.arc(0,-118,58,math.pi,0);c.curve_to(58,-70,20,-50,0,0);c.set_source_rgb(*FR_);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();c.arc(0,-118,22,0,7);c.set_source_rgb(*WHITE);c.fill();c.restore()
def field(c,x,y,s,a):
    w,h=109.7*s,48.8*s;c.save();c.translate(x,y);p=lambda:c.rectangle(-w/2,-h/2,w,h);shadow(c,p,14);p();c.set_source_rgba(.16,.50,.27,a);c.fill_preserve();c.set_source_rgb(*WHITE);c.set_line_width(6);c.stroke()
    for sd in(-1,1):c.rectangle(sd*w/2-(9.14*s if sd>0 else 0),-h/2,9.14*s,h);c.set_source_rgba(*SR,.9);c.fill()
    for k in range(0,11):
        X=-w/2+9.14*s+k*9.144*s;c.move_to(X,-h/2);c.line_to(X,h/2);c.set_source_rgba(1,1,1,.95);c.set_line_width(4 if k in(0,10) else 2.6);c.stroke()
    c.restore()
MON='FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC JAN'.split()
def wheel(c,prog,t,x=540,y=800,ro=400,ri=235,q=False,glow=True):
    p=lambda:c.arc(x,y,ro+16,0,7);shadow(c,p,24);p();c.set_source_rgb(*INK);c.fill()
    for k in range(12):
        a0=-math.pi/2+k*math.pi/6;a1=a0+math.pi/6;on=k<prog or q;sp=k<6
        c.arc(x,y,ro,a0+.012,a1-.012);c.arc_negative(x,y,ri,a1-.012,a0+.012);c.close_path();col=(SY if sp else FB);c.set_source_rgb(*(col if on else (.86,.83,.76)));c.fill()
        m=(a0+a1)/2;r=(ro+ri)/2;text(c,MON[k],x+r*math.cos(m),y+r*math.sin(m)+17,46,(INK if sp else WHITE) if on else (.5,.48,.45),AB)
    c.arc(x,y,ri-10,0,7);c.set_source_rgb(*PAPER);c.fill()
    a=-math.pi/2+prog*math.pi/6 if not q else -math.pi/2+t*5
    c.save();c.translate(x,y);c.rotate(a);c.move_to(ri+14,0);c.line_to(ri-52,-30);c.line_to(ri-52,30);c.close_path();c.set_source_rgb(*FR_);c.fill_preserve();c.set_source_rgb(*WHITE);c.set_line_width(6);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke();c.restore()
def crown(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);P=[(-90,50),(-105,-45),(-52,0),(0,-75),(52,0),(105,-45),(90,50)];c.move_to(*P[0])
    for q in P[1:]:c.line_to(*q)
    c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    for q in(P[1],P[3],P[5]):c.arc(q[0],q[1]-8,15,0,7);c.set_source_rgb(*WHITE);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    c.rectangle(-90,50,180,28);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.restore()
def shield(c,x,y,s,who,t):
    c.save();c.translate(x,y);c.scale(s,s);p=lambda:(c.move_to(-120,-140),c.line_to(120,-140),c.line_to(120,10),c.curve_to(120,100,40,145,0,170),c.curve_to(-40,145,-120,100,-120,10),c.close_path())
    shadow(c,p,18);p();c.set_source_rgb(*(FB if who=='F' else SY));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();text(c,'FRANCE' if who=='F' else 'SPAIN',0,20,56,WHITE if who=='F' else INK,AB if 0 else 'Anton');c.restore();crown(c,x,y-218*s,s*1.05,SY if who=='F' else FR_)
def sword(c,x,y,a,s):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-13,60);c.line_to(-13,-200);c.line_to(0,-240);c.line_to(13,-200);c.line_to(13,60);c.close_path();c.set_source_rgb(.90,.92,.96);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    rr(c,-52,56,104,22,10);c.set_source_rgb(*SY);c.fill_preserve();c.set_source_rgb(*INK);c.stroke();rr(c,-11,78,22,70,10);c.set_source_rgb(.5,.3,.2);c.fill_preserve();c.set_source_rgb(*INK);c.stroke();c.restore()
def boat(c,x,y,who,t):
    c.save();c.translate(x,y+4*math.sin(t*6));c.move_to(-62,0);c.line_to(62,0);c.curve_to(48,42,-48,42,-62,0);c.close_path();c.set_source_rgb(.55,.34,.22);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    c.move_to(0,0);c.line_to(0,-88);c.stroke();flag2=FB if who=='F' else SY;c.rectangle(2,-88,62,40);c.set_source_rgb(*flag2);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();c.restore()
def tent(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.rectangle(-150,-90,300,100);c.set_source_rgb(*PAPER);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    for k,col in((-1,FB),(1,SY)):c.move_to(0,-215);c.line_to(k*180,-88);c.line_to(0,-88);c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    c.move_to(-34,10);c.line_to(-34,-50);c.arc(0,-50,34,math.pi,0);c.line_to(34,10);c.close_path();c.set_source_rgb(*INK);c.fill();c.restore()
def pheasant(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    def st(col,w=9):c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
    for k in range(3):c.move_to(-85,-5+k*12);c.curve_to(-190,-20+k*30,-270,10+k*36,-345,60+k*22);c.curve_to(-250,55+k*26,-180,45+k*14,-80,38);c.close_path();st((.80,.55,.28),7)
    for k in(-10,34):c.move_to(k,75);c.line_to(k+6,140);c.line_to(k+34,142);c.move_to(k+6,140);c.line_to(k-16,146);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    c.save();c.scale(1.45,1);c.arc(0,15,76,0,7);c.restore();st((.72,.36,.18))
    c.move_to(58,-18);c.curve_to(78,-62,84,-92,92,-122);c.line_to(146,-110);c.curve_to(142,-70,132,-30,108,16);c.close_path();st((.12,.42,.36))
    c.arc(122,-128,38,0,7);st((.12,.42,.36));c.move_to(90,-92);c.line_to(145,-80);c.set_source_rgb(*WHITE);c.set_line_width(15);c.stroke()
    c.arc(130,-130,19,0,7);c.set_source_rgb(*FR_);c.fill();c.arc(134,-132,7,0,7);c.set_source_rgb(*INK);c.fill();c.move_to(156,-140);c.line_to(196,-122);c.line_to(156,-114);c.close_path();st(SY,7)
    c.move_to(-60,-12);c.curve_to(-10,-46,60,-20,58,24);c.curve_to(20,58,-50,52,-60,-12);c.close_path();st((.56,.26,.14),7)
    c.restore()
def noentry(c,x,y,r,u):
    if u<=0:return
    q=back(u);c.save();c.translate(x,y);c.scale(q,q);p=lambda:c.arc(0,0,r,0,7);shadow(c,p,16);p();c.set_source_rgb(*WHITE);c.fill();c.arc(0,0,r*.92,0,7);c.set_source_rgb(*SR);c.fill();rr(c,-r*.6,-r*.17,r*1.2,r*.34,8);c.set_source_rgb(*WHITE);c.fill();c.restore()
def ring(c,x,y,r,a0=0,a1=2*math.pi):
    for w,col in((46,INK),(30,SY)):c.arc(x,y,r,a0,a1);c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
def plain(c,col,t,ray=None):
    c.set_source_rgb(*col);c.paint()
    if ray:
        for k in range(12):
            a=k*math.pi/6+t*.12;c.move_to(540,800);c.line_to(540+1700*math.cos(a),800+1700*math.sin(a));c.line_to(540+1700*math.cos(a+.26),800+1700*math.sin(a+.26));c.close_path();c.set_source_rgb(*ray);c.fill()
X=[L[i]-.06 for i in range(12)]
def scene(c,t):
    i=max(k for k in range(12) if t>=X[k] or k==0);u=t-L[i]
    if i<2:
        s=4.3+.12*t;river(c,t,s,0,0,1010);names(c,s,1010)
        if i==0:q=(t-.75)/1.0;v=(t-.65)/.4;calendar(c,JAN,FEB,min(1,max(0,v)));pole(c,540,1010,400,t,'F','S',min(1,max(0,q)))
        else:q=(u-.75)/1.1;v=(u-.6)/.4;calendar(c,JUL,AUG,min(1,max(0,v)));pole(c,540,1010,400,t,'S','F',min(1,max(0,q)))
    elif i==2:
        q=cap(2,'in a river')
        if t<q+.35:emap(c,t,ease((t-L[2]-.75)/(q+.35-L[2]-.75)))
        else:
            v=ease((t-q-.35)/.7);s=lerp(1.9,4.5,v);river(c,t,s,0,0,880);names(c,s if s>3 else 3,880,(t-q-.7)/.25)
        head(c,'PHEASANT ISLAND',330,150,(u)/.25)
    elif i==3:
        s=4.5+.1*u;river(c,t,s,0,0,880);d=back((t-L[3]-.75)/.35)
        if t>L[3]+.75:field(c,540,lerp(1300,880,d),s,.88)
        tag(c,'ISLAND: 1.69 ACRES',540,560,56,PAPER,(u-.15)/.25);tag(c,'FOOTBALL FIELD: 1.32 ACRES',540,1130,52,(.16,.50,.27),(u-1.1)/.25,WHITE)
        head(c,"THAT'S IT?",330,150,(u)/.25)
    elif i==4:
        plain(c,(.95,.90,.78),t,(.97,.93,.83));a=cap(4,'Then');p=6*ease(u/(a-L[4])) if t<a else 6+6*ease((t-a)/1.15);wheel(c,p,t)
        flag(c,450,745,180,'S' if t<a+.1 else 'F',t);c.set_source_rgb(*INK)
        head(c,'SPAIN: FEB TO JUL' if t<a else 'FRANCE: AUG TO JAN',310,130,(u if t<a else t-a)/.25,INK if t<a else WHITE,SY if t<a else FB)
    elif i==5:
        plain(c,(.55,.16,.18),t,(.60,.19,.21));y0=int(1635+24*ease((t-L[5]-.3)/2.6));k=abs(math.sin(t*7))*.10*(t<L[5]+3.4)
        c.save();c.translate(540,800);sword(c,0,60,-.62-k,1.25);sword(c,0,60,.62+k,1.25);c.restore()
        sway=8*math.sin(t*7);shield(c,215+sway,880,.98,'F',t);shield(c,865-sway,880,.98,'S',t)
        head(c,str(y0),400,250,u/.2+.3,INK,PAPER,0);tag(c,'24 YEARS OF WAR',540,1225,66,SY,(t-cap(5,'24')+.1)/.25)
    elif i==6:
        river(c,t,4.9,0,0,960,houses=False);g=cap(6,'So they');tent(c,540,985,1*back((u-.1)/.3) if u>.1 else .001)
        q=ease((t-g+.5)/1.3);boat(c,lerp(90,340,q),lerp(655,800,q),'F',t);boat(c,lerp(1000,745,q),lerp(1240,1095,q),'S',t)
        n=int(24*min(1,max(0,(t-g)/1.5)));head(c,'NEUTRAL GROUND' if t<g else f'MEETING {max(1,n)}',330,150,(u if t<g else 1)/.25)
        if t>=g:
            p=lambda:c.rectangle(110,385,860,150);shadow(c,p,14);p();c.set_source_rgb(*PAPER);c.fill()
            for k in range(n):
                gx=165+(k//5)*165;j=k%5;c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(11);c.set_source_rgb(*SR)
                if j<4:c.move_to(gx+j*28,412);c.line_to(gx+j*28-4,508)
                else:c.move_to(gx-20,492);c.line_to(gx+104,428)
                c.stroke()
    elif i==7:
        plain(c,(.93,.62,.66),t,(.95,.68,.71));d=ease(u/.6);a=lerp(250,110,d)
        ring(c,540-a,830,175);ring(c,540+a,830,175);ring(c,540-a,830,175,-1.1,.1)
        crown(c,540-a,585,1.05,(.45,.62,1));crown(c,540+a,585,1.05,FR_)
        for k in range(16):
            r=np.random.default_rng(k);v=(u*.55+r.random())%1;x=r.uniform(60,1020);y=1330-1100*v;z=r.uniform(14,28);c.save();c.translate(x,y);c.scale(z/20,z/20);c.move_to(0,14);c.curve_to(-34,-12,-14,-32,0,-12);c.curve_to(14,-32,34,-12,0,14);c.set_source_rgba(1,1,1,.8*math.sin(v*3.14));c.fill();c.restore()
        head(c,'ROYAL WEDDING',390,150,u/.25);tag(c,'LOUIS XIV + MARIA THERESA, 1660',540,1130,42,PAPER,(u-.35)/.25)
    elif i==8:
        plain(c,(.30,.46,.52),t);a=cap(8,'They never');b=cap(8,'They share');v=ease(u/.35);c.save();c.translate(540,790+900*(1-v));c.rotate(-.03)
        p=lambda:c.rectangle(-400,-470,800,900);shadow(c,p,30);p();c.set_source_rgb(*PAPER);c.fill();c.rectangle(-372,-442,744,844);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
        text(c,'PHEASANT ISLAND',0,-330,96,INK);text(c,'WHO OWNS IT?',0,-245,54,SR,AB);c.move_to(-320,-205);c.line_to(320,-205);c.set_line_width(4);c.set_source_rgb(*INK);c.stroke()
        for k,(s,w) in enumerate((('FRANCE','F'),('SPAIN','S'))):
            y=-90+k*170;c.rectangle(-310,y-50,96,96);c.set_line_width(9);c.set_source_rgb(*INK);c.stroke();text(c,s,-175,y+42,100,INK,al=0);flag(c,130,y-48,150,w,t)
            if t>b-.02:
                m=ease((t-b-.03*k*4)/.2);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20);c.set_source_rgb(*SR);c.move_to(-296,y-6)
                c.line_to(lerp(-296,-266,min(1,m*2)),lerp(y-6,y+30,min(1,m*2)))
                if m>.5:c.line_to(lerp(-266,-196,m*2-1),lerp(y+30,y-66,m*2-1))
                c.stroke()
        if t>a:
            z=1 if t<b else 0
            if z:text(c,'pick one',0,250,60,(.55,.52,.50),AB,a=ease((t-a)/.2))
        if t>b:
            z=(t-b-.15)/.18
            if z>0:q=lerp(2.2,1,ease(z));c.save();c.translate(0,285);c.rotate(-.12);c.scale(q,q);rr(c,-265,-85,530,150,18);c.set_source_rgba(*SR,ease(z));c.set_line_width(13);c.stroke();text(c,'SHARED',0,50,140,SR,a=ease(z));c.restore()
        c.restore()
    elif i==9:
        s=4.5+.1*u;river(c,t,s,0,0,900);a=cap(9,'Usually')
        if t<a:head(c,'POPULATION: 0',330,160,u/.25)
        else:head(c,'CLOSED TO VISITORS',330,140,(t-a)/.25,WHITE,SR)
        noentry(c,540,890,170,(t-a-.1)/.25)
        tag(c,'view it from the riverbank',540,1200,46,PAPER,(t-a-.4)/.25)
    elif i==10:
        s=6.6;river(c,t,s,0,0,960);a=cap(10,'There');v=(t-a)/.35
        if v<1:c.push_group();pheasant(c,560,lerp(860,840,abs(math.sin(t*6))),1.35*(1+.5*ease(v)));c.pop_group_to_source();c.paint_with_alpha(1-ease(v))
        if v>0:
            for k in range(9):
                an=k*.7;r=60+230*ease(v/1.6);c.arc(540+r*math.cos(an),850+r*.7*math.sin(an),46*(1-ease(v/2.2)),0,7);c.set_source_rgba(1,1,1,.85*(1-ease(v/2.2)));c.fill()
        head(c,'PHEASANTS: ?' if t<a else 'PHEASANTS: 0',330,170,(u if t<a else t-a)/.25)
    else:
        s=4.4+.05*u;river(c,t,s,0,0,1010);q=cap(11,'whose');calendar(c,('TODAY','?',INK),('TODAY','?',INK),1)
        pole(c,540,1010,400,t,'F' if int(u*3.2)%2 else 'S','S',0)
        tag(c,'FRANCE?',205,1010-80*s,58,FB,(t-q)/.25,WHITE,-.03);tag(c,'SPAIN?',880,1275,58,SY,(t-q-.2)/.25,INK,-.03)
def frame(t):
    s,c=surf();scene(c,t);captions(c,T,t,1440,86,WHITE,AB,24,INK);im=out(s)
    return np.clip(im.astype(np.float32)+GR[...,None],0,255).astype(np.uint8)
def mus(p):music(p,DUR,104,[[220,277.2,329.6,415.3],[146.8,220,293.7,370],[164.8,207.7,246.9,329.6],[185,220,277.2,370]],'bounce',[L[k] for k in(1,2,4,5,6,7,8,9,10,11)],9)
if __name__=='__main__':main(frame,DUR,'island',mus)
