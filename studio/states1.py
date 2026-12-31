"""Every US state is #1 at something. Short: 16-bit style pixel game, drawn at 270x480 and scaled up 4x. States and heights come from real data."""
import os,cairocffi as C
import kit
from kit import *
w,h=270,480
T=json.load(open('states1.json'));DUR=round(T[-1]['e']+1.6,2);L=[r['t'] for r in T];E=[r['e'] for r in T]
wd=lambda i,s,k=0:[q for q,x in T[i]['w'] if x.startswith(s)][k]
PS='Press Start 2P';PX='Pixelify Sans'
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
K,WH,YE,RD,GR,DG,BL,SK,OR,BR,TN,GY,PK,CY=map(hx,('1a1c2c','fff6e0','ffcd3c','e8433f','63c64d','2f8a4a','2a4fa8','73d3f5','f58b2e','7a4526','e0a868','8b93af','ff9e8a','41e0d0'))
FO=C.FontOptions();FO.set_antialias(C.ANTIALIAS_NONE);FO.set_hint_metrics(C.HINT_METRICS_OFF)
def seg(t,a,b):return min(1,max(0,(t-a)/(b-a)))
def ez(t,a,b):return ease(seg(t,a,b))
def R(c,x,y,a,b,col,al=1):c.rectangle(round(x),round(y),round(a),round(b));c.set_source_rgba(*col,al);c.fill()
def tx(c,s,x,y,z=8,col=WH,al=.5,sh=K):
    """pixel text, z must be a multiple of 8, y is the top"""
    c.select_font_face(PS);c.set_font_size(z);c.set_font_options(FO);x=round(x-len(s)*z*al);y=round(y)+z
    k=max(1,z//8)
    if sh:
        c.set_source_rgb(*sh)
        for a,b in((-k,0),(k,0),(0,-k),(0,k),(k,2*k),(-k,2*k),(0,2*k)):c.move_to(x+a,y+b);c.show_text(s)
    c.set_source_rgb(*col);c.move_to(x,y);c.show_text(s)
PAL={'k':K,'w':WH,'y':YE,'r':RD,'g':GR,'d':DG,'b':BL,'s':SK,'o':OR,'n':BR,'t':TN,'e':GY,'p':PK,'c':CY}
def sp(c,S,x,y,k=1,flip=False):
    n=max(map(len,S))
    for j,r in enumerate(S):
        for i,q in enumerate(r):
            if q in PAL:
                c.rectangle(round(x)+(n-1-i if flip else i)*k,round(y)+j*k,k,k);c.set_source_rgb(*PAL[q]);c.fill()
NUT=["  kkk  "," kttnk ","ktntttk","kttttnk"," kttk  "," ktnk  ","kttttk ","ktntttk","kttttnk"," kttnk ","  kkk  "]
PEACH=["      nkdd  ","  kkkknddgk "," kppppkpppk ","kpwppppkpppk","kpwppppkpppk","kppppppkpook","kppppppkpook"," kpppppkook "," kkoooopkkk ","   kkkkkk   "]
BEE=[["  kww kk   "," kwwwkww k "," kwwkwwk   ","  kykykyrk ","kkykykyrwk "," kykykyykk ","  kkkkkk   "],["           ","   kkkkk   ","  kwwwwwk  ","  kykykyrk ","kkykykyrwk "," kykykyykk ","  kkkkkk   "]]
MAN=[["  yyy  "," yyywy "," kttk  "," tttt  "," rrrr  ","rrrrrr ","t rr t "," bbbb  "," bb bb ","nn  nn "],["  yyy  "," yyywy "," kttk  "," tttt  "," rrrr  "," rrrrt "," trr   "," bbbb  ","  bbb  ","  nnn  "]]
CAR=["     kkkkkkk       ","    krssksssk      ","   krsssksssrk     ","kkkrrrrrrrrrrrkkkk ","krrrrrrrrrrrrrrrryk","krrkkkrrrrrrkkkrrrk","kkkeeekkkkkkeeekkkk","  keeek    keeek   ","   kkk      kkk    "]
PALM=["  dd   ddd  "," ddgd dgggd ","dgggdddggdgd","dg dggggd gd","d dggngggd d"," dgd n  dgd "," d   nn  d  ","     nn     ","     nt     ","    nn      ","    nt      ","    nn      ","   nnn      ","   nnt      "]
CROWN=["y   y   y","yy yyy yy","yyyyyyyyy","yryyryyry","yyyyyyyyy"]
# ---------- geography
FE={f['properties']['name']:[np.array(r[0]) for r in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']])] for f in json.load(open('states.json'))['features']}
NO=('Puerto Rico','Guam','American Samoa','Commonwealth of the Northern Mariana Islands','United States Virgin Islands','District of Columbia')
FE={k:v for k,v in FE.items() if k not in NO};assert len(FE)==50,len(FE)
def albers(p):
    q=np.radians(np.asarray(p,float));a,b,f0,l0=map(math.radians,(29.5,45.5,37.5,-96));n=(math.sin(a)+math.sin(b))/2;cc=math.cos(a)**2+2*n*math.sin(a)
    r=np.sqrt(cc-2*n*np.sin(q[...,1]))/n;r0=math.sqrt(cc-2*n*math.sin(f0))/n;th=n*(q[...,0]-l0);return np.stack([r*np.sin(th),r*np.cos(th)-r0],-1)
AL={k:[albers(r) for r in v if len(r)>8] for k,v in FE.items() if k not in('Alaska','Hawaii')}
def inset(k,x,y,s,keep):
    o=[]
    for r in FE[k]:
        r=r.copy();r[:,0]=np.where(r[:,0]>0,r[:,0]-360,r[:,0])
        if keep(r):m=np.radians(r.mean(0)[1]) if k!='Alaska' else math.radians(63);o.append(np.stack([x+(r[:,0]+(157 if k=='Hawaii' else 152))*math.cos(m)*s,y-(r[:,1]-(20.5 if k=='Hawaii' else 63))*s],-1))
    return o
AL['Alaska']=inset('Alaska',-.33,.30,.0052,lambda r:len(r)>15 and r[:,0].min()>-172);AL['Hawaii']=inset('Hawaii',-.17,.33,.011,lambda r:len(r)>3 and r[:,0].min()>-161)
def path(c,rs,X):
    for r in rs:
        q=X(r);c.move_to(*q[0])
        for p in q[1:]:c.line_to(*p)
        c.close_path()
def shape(c,k,x,y,wd_,fill,edge=K,lw=3,clip=None):
    """one state fitted to width wd_, centre x,y"""
    rs=AL[k];a=np.concatenate(rs);lo,hi=a.min(0),a.max(0);s=wd_/(hi-lo)[0];X=lambda r:(r-(lo+hi)/2)*s+(x,y)
    path(c,rs,X);c.set_source_rgb(*edge);c.set_line_width(lw*2);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    path(c,rs,X);c.set_source_rgb(*fill);c.fill()
    if clip:c.save();path(c,rs,X);c.clip();clip((y-(hi-lo)[1]*s/2,y+(hi-lo)[1]*s/2));c.restore()
COLS=[hx(q) for q in('5fbf5a','f0b541','e8735a','58a6e0','b078d8','4fc3a8')]
CO_={k:COLS[i*7%6] for i,k in enumerate(sorted(FE))}
CEN={k:max(v,key=len).mean(0) if k!='Michigan' else np.array(albers((-84.7,43.4))) for k,v in AL.items()}
def usmap(c,cx,cy,s,ctr,lit,hot=None):
    X=lambda r:(np.asarray(r)-ctr)*s+(cx,cy)
    for k,rs in AL.items():
        on=lit(k);path(c,rs,X);c.set_source_rgb(*(YE if k==hot else CO_[k] if on else hx('46507a')));c.fill_preserve();c.set_source_rgb(*K);c.set_line_width(1.6);c.stroke()
    return X
def badge(c,x,y,u):
    if u<=0:return
    d=0 if u>=1 else round(8*math.sin(u*math.pi));x,y=round(x),round(y)-d
    R(c,x-10,y-7,20,14,K);R(c,x-9,y-6,18,12,YE);tx(c,'#1',x,y-4,8,RD,sh=None)
def sky(c,a,b,y1=480,n=10):
    for i in range(n):u=i/(n-1);R(c,0,y1*i/n,w,y1/n+1,tuple(lerp(p,q,u) for p,q in zip(a,b)))
def head(c,nm,what,t,t0,col=YE,z=None):
    """level card: state name and its title"""
    u=ez(t,t0,t0+.16);z=z or (24 if len(what)<=10 else 16);x=135+(1-u)*280
    tx(c,nm,x,40,16,WH)
    if t>t0+.0:
        pass
    return lambda t1:(tx(c,what,135,64 if t>=t1+.08 else 58,z,col) if t>=t1 else None)
def star(c,x,y,t,n=14,t0=0,col=(YE,WH,RD,CY)):
    q=t-t0
    if 0<q<.9:
        g=np.random.default_rng(int(t0*100))
        for i in range(n):a=g.uniform(0,6.28);v=g.uniform(50,130);R(c,x+math.cos(a)*v*q,y+math.sin(a)*v*q+120*q*q,3,3,col[i%4])
ORDER=sorted(FE);R_=np.random.default_rng(5);LITAT={k:.12+1.35*u for k,u in zip(R_.permutation(ORDER),np.linspace(0,1,50))}
POST='AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split()
def roster(c,t,y0,lit,cur=None,blink=True):
    for i,(k,p) in enumerate(zip(ORDER,POST)):
        x=10+(i%10)*25;y=y0+(i//10)*20;on=lit(k);R(c,x,y,23,18,K);R(c,x+1,y+1,21,16,CO_[k] if on else hx('313a63'));tx(c,p,x+12,y+5,8,WH if on else hx('6b76a8'),sh=K if on else None)
        if cur==k and (not blink or int(t*8)%2==0):
            for a in((x-2,y-2,27,2),(x-2,y+18,27,2),(x-2,y-2,2,22),(x+23,y-2,2,22)):R(c,*a,YE)
def sea(c,t,y0=0,y1=480):
    R(c,0,y0,w,y1-y0,hx('27408b'))
    g=np.random.default_rng(2)
    for i in range(70):
        x=(g.uniform(0,w)+t*6)%w;y=g.uniform(y0,y1)
        if int(t*3+i)%3:R(c,x,y,g.integers(4,9),1,hx('4a72c8'))
# ---------- 0 select screen
def s0(c,t):
    sea(c,t);go=ez(t,L[1]-.35,L[1]-.02);lit=lambda k:t>LITAT[k]
    X=usmap(c,135+0*go,lerp(178,190,go),lerp(300,1500,go),np.array([0,0])*(1-go)+CEN['Georgia']*go,lit,'Georgia' if go>0 else None)
    if go<.02:
        for k in ORDER:
            if t>LITAT[k] and (hash_(k)%3==0 or t-LITAT[k]<.25):badge(c,*X(CEN[k]),seg(t,LITAT[k],LITAT[k]+.18))
    if go<.6:
        tx(c,'EVERY STATE',135,46,16,WH);tx(c,'IS #1',135,68,24,YE)
        roster(c,t,376,lit,ORDER[int(t*14)%50] if t<L[1]-.45 else 'Georgia',False)
def hash_(k):return sum(map(ord,k))
# ---------- 1 Georgia
G1=np.random.default_rng(8);NP=[(G1.uniform(70,200),G1.uniform(0,1.15),G1.integers(0,2)) for _ in range(70)]
def s1(c,t):
    a=L[1];sky(c,hx('5cc9f5'),hx('d8f4ff'),350)
    for i in range(5):x=(i*70+t*7)%340-40;y=120+(i*53)%70;R(c,x,y,34,8,WH);R(c,x+7,y-6,18,6,WH)
    R(c,0,340,w,140,hx('b4552d'));R(c,0,340,w,6,GR)
    for i in range(12):
        for j in range(4):x=(i*26+j*13)%280-6;y=372+j*28;R(c,x,y,14,4,hx('8e3d20'));R(c,x+5,y-6,4,6,GR);R(c,x+2,y-9,10,4,DG)
    pn=wd(1,'peanut');mo=wd(1,'more');f=.5165*ez(t,mo-.35,mo+.75)
    def fill(b):
        y=lerp(b[1],b[0],f)
        if f<=0:return
        R(c,0,y,w,300,TN);g=np.random.default_rng(1)
        for yy in range(int(b[1]),int(y)-12,-9):
            for xx in range(50,220,9):sp(c,NUT,xx+g.integers(-2,3),yy-4+g.integers(-2,3))
        R(c,0,y-1,w,2,WH)
    shape(c,'Georgia',135,215,150,hx('7ad06a'),clip=fill)
    q=head(c,'GEORGIA','#1 PEANUTS',t,a);q(pn)
    pe=wd(1,'peaches')
    if t<pe:sp(c,PEACH,135-30,190-abs(math.sin(t*9))*10,5)
    elif t<pn+.5:
        d=t-pe-.25;sp(c,PEACH,105+max(0,d)*260,190-max(0,d)*220+max(0,d)**2*900,5)
        if d<.18:
            for i in range(-9,10):
                for g in(-1,1):R(c,135+i*4-4,212+g*i*4-4,9,9,RD)
    if t>pn:
        for x,u,s in NP:
            d=t-pn-u
            if 0<d<.55:sp(c,NUT,x,96+d*430,2)
        star(c,135,80,t,t0=pn)
    if t>mo:
        tx(c,f'{f*100:.0f}%',135,226,24,WH);R(c,29,308,212,18,K);R(c,31,310,208*f,14,TN);R(c,31+208*.5,306,2,22,WH);tx(c,'US CROP 2025',135,313,8,WH)
# ---------- 2 Florida (side scroller)
def s2(c,t):
    a=L[2];fl=wd(2,"it's") if any(x.startswith("it's") for _,x in T[2]['w']) else 0
    fl=wd(2,"it's");ks=wd(2,'kansas');v=ez(t,fl-.08,fl+.3)
    if v<.5:sky(c,hx('f7a64a'),hx('ffe6a0'),350)
    else:sky(c,hx('38b6f0'),hx('c6f3ff'),350)
    X=(t-a)*190;G=330
    sun=(212,130);R(c,sun[0]-14,sun[1]-14,28,28,YE);R(c,sun[0]-18,sun[1]-9,36,18,YE);R(c,sun[0]-9,sun[1]-18,18,36,YE)
    B=lambda x:9*math.sin(x/33)+5*math.sin(x/14+1) # gentle bumps, exaggerated
    ed=(fl-a)*190+75 # world x where Florida begins
    H_=lambda x:G-(B(x)+8)*min(1,max(0,(ed-x)/30))
    for i in range(0,w,3):
        x=i+X;y=H_(x);F=x>ed;R(c,i,y,3,480-y,hx('e3c06a') if not F else hx('f2dc9a'));R(c,i,y,3,5,hx('c08a2c') if not F else GR)
        if not F and int(x/3)%3==0:R(c,i,y-9-(int(x)%5),2,9,YE)
    for i in range(12):
        x=ed+30+i*62-X
        if -30<x<w+10:sp(c,PALM,x,G-42,3)
    cx=70;y=H_(cx+X+28);an=math.atan2(H_(cx+X+45)-H_(cx+X+8),37);c.save();c.translate(cx+28,round(y));c.rotate(an);sp(c,CAR,-28,-26,3);c.restore()
    tx(c,'FLATTEST STATE?' if t<fl else 'FLORIDA',135,40,16,WH)
    if t>=fl:tx(c,'#1 FLATTEST',135,64,16,YE);star(c,135,80,t,t0=fl)
    if t<fl:
        shape(c,'Kansas',135,150+(1-ez(t,a,a+.2))*-160,130,hx('f0d060'));tx(c,'KANSAS',135,138,8,K,sh=None)
        if t>ks-.25:tx(c,'NOPE, 7TH',135,154,16,RD,sh=WH)
    else:
        shape(c,'Florida',120,175+(1-back(seg(t,fl,fl+.25)))*-120,150,hx('8be070'))
    tx(c,'48 STATES RANKED, 2014 KU STUDY',135,406,8,K,sh=None)
# ---------- 3 North Dakota
HB=[('N. DAKOTA',30.820,YE),('CALIF.',11.025,GY),('MONTANA',10.455,GY)]
def s3(c,t):
    a=L[3];sky(c,hx('1d2b5c'),hx('7f9fd8'),350);nd=wd(3,'chilly')
    g=np.random.default_rng(4)
    for i in range(6):x=i*52-10;R(c,x,318,40,30,hx('dfe9ff'));R(c,x+10,308,22,12,hx('dfe9ff'))
    R(c,0,335,w,145,hx('eef4ff'));R(c,0,335,w,4,WH)
    f=ez(t,a+.05,nd+.7)
    def fill(b):
        y=lerp(b[1],b[0]-3,f);R(c,0,y,w,300,hx('f7a81b'))
        for j in range(-1,9):
            for i in range(-1,14):
                x=40+i*18+(j%2)*9;yy=b[0]+j*15
                if yy>y-4:R(c,x,yy,13,10,hx('ffd257'));R(c,x+3,yy-2,7,14,hx('ffd257'))
        R(c,0,y,w,3,hx('fff0b0'))
    shape(c,'North Dakota',135,162,190,hx('6e7fb8'),clip=fill)
    for i,x in enumerate((60,92,128,170,204)): # drips
        k=max(0,f-.55)*(18+(i*7)%16)*2;R(c,x,212,6,k,hx('f7a81b'));R(c,x+1,212+k,4,3,hx('ffd257'))
    for i in range(7):
        x=(i*47+t*(55+9*i))%330-40;y=118+(i*37)%120+9*math.sin(t*5+i);sp(c,BEE[int(t*20+i)%2],x,y,2 if i%3 else 3)
    for i in range(80):x=(g.uniform(0,w)+t*14+4*math.sin(t+i))%w;y=(g.uniform(0,h)+t*g.uniform(40,80))%h;R(c,x,y,2,2,WH)
    tx(c,'HONEY CHAMPION?' if t<nd else 'NORTH DAKOTA',135,40,16,WH)
    if t>=nd:tx(c,'#1 HONEY',135,64,24,YE);star(c,135,80,t,t0=nd)
    for i,(n,v,col) in enumerate(HB):
        u=ez(t,a+.35+i*.1,a+1.2+i*.1);y=252+i*26;R(c,14,y,242,22,K);R(c,16,y+2,238*v/30.82*u,18,hx('f7a81b') if i==0 and t>=nd else hx('7384b5'));tx(c,n if i or t>=nd else '???',22,y+8,8,WH,0);tx(c,f'{v*u:.1f}M LB',250,y+8,8,WH,1)
    tx(c,'2025, USDA',135,406,8,hx('46507a'),sh=None)
# ---------- 4 Kentucky cave (platformer)
def s4(c,t):
    a=L[4];u=seg(t,a,E[4]+.15);R(c,0,0,w,h,hx('2b1b2e'));cam=lerp(0,150,ez(t,a+.25,a+1.0))
    Y=lambda y:y-cam
    if cam<150:
        sky(c,hx('7fd0ff'),hx('d8f6ff'),max(1,Y(250)));R(c,0,Y(244),w,14,GR);R(c,0,Y(254),w,6,DG)
        for i in range(6):R(c,i*50+12,Y(214),6,30,BR);R(c,i*50,Y(188),30,30,DG);R(c,i*50+5,Y(182),18,8,DG)
    R(c,0,Y(258),w,500,hx('5a3b3a'));g=np.random.default_rng(9);sx=(t-a)*46
    for i in range(130):x=(g.uniform(0,900)-sx)%340-20;R(c,x,Y(g.uniform(262,700)),g.integers(6,16),3,hx('47292f'))
    LV=[(300,0),(362,1),(424,0),(486,1)]
    for j,(y,d) in enumerate(LV): # passages with stalactites
        R(c,0,Y(y),w,42,hx('1b1020'))
        for i in range(-1,16):
            x=(i*23+j*11-sx)%360-30;k=5+(i*7+j*3)%11;R(c,x,Y(y),7,k,hx('8a5f56'));R(c,x+2,Y(y)+k,3,4,hx('8a5f56'));R(c,x+12,Y(y)+42-k//2,6,k//2,hx('8a5f56'))
        x=(230-j*30-sx*(1 if d else .5))%240+6;R(c,x,Y(y-22),22,24,hx('1b1020'))
        for r in range(6):R(c,x+4,Y(y-20+r*7),14,2,TN)
        R(c,x+3,Y(y-22),2,46,TN);R(c,x+17,Y(y-22),2,46,TN)
        pu=u*4.4-j
        px=(20+pu*200) if d==0 else (240-pu*200)
        if 0<pu<1.15:
            for q in range(9):R(c,px+(24+q*7 if d==0 else -10-q*7),Y(y)+22-q,7,6+q*2,YE,.42-q*.04)
            sp(c,MAN[int(t*10)%2],px,Y(y)+12,3,flip=d==1)
        if 0<pu:
            for q in range(0,int(min(1,pu)*230),12):x=(14+q) if d==0 else (252-q);R(c,x,Y(y)+37,4,2,CY)
    R(c,0,0,w,96,hx('2b1b2e') if cam>120 else hx('7fd0ff'),1 if cam>120 else 0)
    tx(c,'KENTUCKY',135,40,16,WH);z=wd(4,'longest')
    if t>=z:tx(c,'#1 LONGEST CAVE',135,64,16,YE);star(c,135,80,t,t0=z)
    n=ez(t,a+.4,E[4]-.25);R(c,42,92,186,44,K);R(c,44,94,182,40,hx('3d2a55'));tx(c,f'{426*n:.0f} MILES',135,99,16,YE);tx(c,f'{686*n:.0f} KM MAPPED',135,121,8,WH)
    if n>.35:R(c,14,404,242,30,K);tx(c,'LONDON TO EDINBURGH IS',135,408,8,CY,sh=None);tx(c,'ONLY ABOUT 330 MILES',135,421,8,CY,sh=None)
# ---------- 5 Wyoming geysers
GX=[(135,1.0,0),(48,.62,.35),(222,.7,.6),(92,.48,.9),(180,.52,1.15),(18,.4,1.4),(252,.44,1.6)]
def s5(c,t):
    a=L[5];sky(c,hx('32195c'),hx('ff8f6b'),340);gy=wd(5,'geyser');g=np.random.default_rng(3)
    for i in range(40):
        if int(t*4+i)%5:R(c,g.uniform(0,w),g.uniform(0,170),2,2,WH)
    for i in range(0,w,3):y=262+22*math.sin(i/40+1)+9*math.sin(i/11);R(c,i,y,3,120,hx('4a2f6b'))
    R(c,0,318,w,170,hx('e7d2b0'));R(c,0,318,w,4,WH)
    for i in range(5):c.save();c.translate(30+i*56,440+(i%2)*14);c.scale(1,.35);c.arc(0,0,24,0,7);c.set_source_rgb(*OR);c.fill();c.arc(0,0,18,0,7);c.set_source_rgb(*YE);c.fill();c.arc(0,0,12,0,7);c.set_source_rgb(*CY);c.fill();c.restore()
    for q,(x,s,d) in reversed(list(enumerate(GX))):
        t0=(gy-.12 if q==0 else gy+d);u=t-t0;b=322-(0 if q==0 else 2)
        for k in range(4):R(c,x-(16-k*3)*s,b-k*4*s,(32-k*6)*s,5,hx('b89a78'))
        if u<=0:R(c,x-3,b-20*s-(t*30+q*7)%20,5,4,WH,.6);continue
        H=200*s*min(1,back(min(1,u/.35)))*(1+.05*math.sin(t*17+q));r=np.random.default_rng(q)
        for y in range(0,int(H),4):
            f=y/H;ww=(6+20*f**2)*s+2*math.sin(t*30+y);R(c,x-ww/2,b-14*s-y,ww,4,WH if (y//4+int(t*30))%3 else SK)
        for i in range(34):
            p=(r.uniform()+t*1.7)%1;vx=r.uniform(-34,34)*s;yy=b-14*s-H+110*s*p*p-26*s*math.sin(p*3.1);R(c,x+vx*p*1.3,yy,3,3,WH if i%2 else SK)
        for i in range(7):R(c,x-20*s+i*6*s+3*math.sin(t*5+i),b-14*s-H-8*s-5*(i%3),10*s,9*s,WH,.9)
    tx(c,'WYOMING',135,40,16,WH)
    if t>=gy:tx(c,'#1 GEYSERS',135,64,24,YE);star(c,135,80,t,t0=gy)
    ov=wd(5,'over')
    if t>wd(5,'yellowstone'):
        f=.52*ez(t,ov-.5,ov+.4);R(c,14,398,242,34,K);R(c,16,400,238,30,hx('6b5a8c'));R(c,16,400,238*f,30,CY)
        tx(c,'YELLOWSTONE',68,405,8,K,sh=None) if f>.4 else None;tx(c,'OVER HALF',66,417,8,K,sh=None) if f>.5 else None
        tx(c,'REST OF',198,405,8,WH,sh=None);tx(c,'THE WORLD',198,417,8,WH,sh=None)
# ---------- 6 Colorado: real high points against Colorado's low point
HI=[('FL',345),('DE',448),('LA',535),('MS',807),('RI',811),('IL',1235),('IN',1257),('OH',1549),('IA',1671),('MO',1772),('NJ',1803),('WI',1951),('MI',1979),('MN',2301),('CT',2379),('AL',2407),('AR',2753),('PA',3213)]
assert len(HI)==18 and max(v for _,v in HI)<3317
def s6(c,t):
    a=L[6];lo=wd(6,'lowest');be=wd(6,'beats');zo=ez(t,lo-.35,lo+.35);k=lerp(.0138,.047,zo);B=340;Y=lambda f:B-f*k
    sky(c,hx('2f7fe0'),hx('c9efff'),B)
    for i in range(4):x=(i*90+t*9)%360-50;R(c,x,150+i*17,40,7,WH);R(c,x+9,144+i*17,20,6,WH)
    # Colorado block: floor at 3,317 ft, top 14,440 ft
    PR=[3700,4200,5200,5300,7600,9800,12900,11800,14440,12600,13900,11000,13200,9400,10800,8000,7000,6500]
    x0=0;ww=w/len(PR);R(c,0,Y(3317)-1,w,3,WH)
    for i in range(w//3):
        q=i*3/ww;j=int(q);v=lerp(PR[min(17,j)],PR[min(17,j+1)],q-j);v+=(330 if v>7000 else 60)*math.sin(i*2.1)
        v=max(v,3500);y=max(-5,Y(v));R(c,i*3,y,3,Y(3317)-y,hx('a8623c'));R(c,i*3,y,3,max(0,min(Y(10800)-y,Y(3317)-y)),hx('7d86a8'));
        if v>11400:R(c,i*3,y,3,max(0,Y(11400)-y),WH)
        R(c,i*3,max(y,Y(5600)),3,max(0,Y(3317)-max(y,Y(5600))),hx('6fae4e'))
    R(c,0,Y(3317),w,B-Y(3317),hx('1f2f66'));R(c,0,Y(3317),w,3,YE)
    for i,(n,v) in enumerate(HI):
        u=ez(t,lo+.45+i*.055,lo+.7+i*.055);x=5+i*14.6;y=Y(v*u);R(c,x,y,12,B-y,CO_[ORDER[POST.index(n)]]);R(c,x,y,12,2,WH)
    R(c,0,B,w,140,hx('24346e'))
    for i,(n,v) in enumerate(HI):
        if t>lo+.45+i*.055:tx(c,n[0],5+i*14.6+6,B+3,8,WH,sh=None);tx(c,n[1],5+i*14.6+6,B+12,8,WH,sh=None)
    if zo<.5 or 1:
        if zo<.03:tx(c,'14,440 FT',206,122,8,WH)
    if zo>.6:
        R(c,28,Y(3317)-34,214,30,K);tx(c,"COLORADO'S LOWEST POINT",135,Y(3317)-30,8,YE,sh=None);tx(c,'3,317 FT (1,011 M)',135,Y(3317)-17,8,WH,sh=None)
    tx(c,'COLORADO',135,40,16,WH);z=wd(6,'high')
    if t>=z:tx(c,'#1 HIGHEST',135,64,16,YE);tx(c,'BY AVERAGE ELEVATION',135,86,8,WH);star(c,135,80,t,t0=z)
    e=wd(6,'eighteen')
    if t>e:R(c,40,400,190,30,K);R(c,42,402,186,26,RD);tx(c,'18 STATES BEATEN',135,411,8,WH,sh=None)
    elif t>be:tx(c,'HIGHEST POINT, EACH STATE',135,411,8,WH,sh=None)
# ---------- like and subscribe, pixel style. CTA=FOLLOW makes the Facebook version
CTA=os.environ.get('CTA','SUBSCRIBE')
THUMB=["     kk    ","    kwwk   ","    kwwk   ","   kwwwk   ","kkkwwwwkkkk","kwkwwwwwwwk","kwkwwwwwwk ","kwkwwwwwwwk","kwkwwwwwwk ","kkkkkkkkk  "]
HAND=["  kk      ","  kwk     ","  kwk     ","  kwkkk   ","  kwkwkkk ","kkkwwwwwkk","kwkwwwwwwk","kwwwwwwwwk"," kwwwwwwwk","  kwwwwwk ","  kkkkkkk "]
def buttons(c,t,t0):
    lk,sb=t0+.75,t0+1.55;y=337+round((1-back(seg(t,t0,t0+.25)))*150)
    for x,q,wd_,col,lab in((16,lk,86,hx('3f7bff'),'LIKE'),(110,sb,144,RD,CTA)):
        on=t>=q;d=2 if q<=t<q+.12 else 0;done=on and lab!='LIKE'
        R(c,x,y+3,wd_,27,K);R(c,x,y+d,wd_,27,K);R(c,x+2,y+2+d,wd_-4,21,(DG if done else GR) if on else col);R(c,x+2,y+2+d,wd_-4,2,WH,.45)
        if lab=='LIKE':sp(c,THUMB,x+7,y+7+d-(round(6*math.sin(seg(t,q,q+.3)*math.pi)) if on else 0),1.5);tx(c,'LIKED' if on else lab,x+(56 if on else 52),y+9+d,8,WH)
        else:tx(c,({'SUBSCRIBE':'SUBSCRIBED!','FOLLOW':'FOLLOWING!'}[CTA] if on else CTA),x+wd_/2,y+9+d,8,WH)
        star(c,x+wd_/2,y+8,t,18,q)
    P=[(t0,(250,420)),(lk-.05,(62,350)),(lk+.25,(62,350)),(sb-.05,(186,350)),(sb+.3,(186,350)),(sb+.9,(236,400))];pos=P[-1][1]
    for (a,p),(b,q) in zip(P,P[1:]):
        if a<=t<=b:u=ez(t,a,b);pos=(lerp(p[0],q[0],u),lerp(p[1],q[1],u));break
    if t>t0:sp(c,HAND,pos[0],pos[1]+(3 if any(abs(t-q)<.07 for q in(lk,sb)) else 0),2)
# ---------- 7 pick your home
WO=[(f['properties']['name'],np.array(r[0])) for f in json.load(open('world.json'))['features'] for r in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']])]
WO=[(n,np.stack([np.where(r[:,0]<0,r[:,0]+360,r[:,0]),r[:,1]],-1) if np.ptp(r[:,0])>300 else r) for n,r in WO if len(r)>10 and n!='Antarctica']
HOME=[('USA',(-98,39),'United States of America'),('UK',(-2,53),'United Kingdom'),('AUSTRALIA',(134,-25),'Australia'),('CANADA',(-105,56),'Canada'),('IRELAND',(-8,53),'Ireland'),('YOU?',(20,20),None)]
def s7(c,t):
    a=L[7];sea(c,t);i=min(5,int((t-a)/.3));nm,p,full=HOME[i];X=lambda r:np.stack([135+np.asarray(r,float)[...,0]*.74,222-np.asarray(r,float)[...,1]*.95],-1)
    for n,r in WO:path(c,[r],X);c.set_source_rgb(*(YE if n==full or i==5 and int(t*6)%2 else COLS[hash_(n)%6]));c.fill_preserve();c.set_source_rgb(*K);c.set_line_width(.7);c.stroke()
    x,y=X(p)
    if i<5:
        for s in(-1,1):
            for q in(-1,1):R(c,x+s*14-(5 if s>0 else 0),y+q*14,6,2,WH);R(c,x+s*14,y+q*14-(5 if q>0 else 0),2,6,WH)
    tx(c,'SELECT HOME',135,46,16,WH);tx(c,nm,135,68,24,YE)
    R(c,22,306,226,24,K);R(c,24,308,222,20,hx('3d2a55'));tx(c,'#1 AT: '+'?'*(1+int(t*5)%3)+('_' if int(t*4)%2 else ''),40,314,8,WH,0,sh=None)
    roster(c,t,404,lambda k:1);buttons(c,t,a+.35)
S=[s0,s1,s2,s3,s4,s5,s6,s7]
def caps(c,t):
    cur=None
    for r in T:
        for q,s in r['cap']:
            if q<=t<=r['e']+.15:cur=(q,s)
    if cur:
        q,s=cur;z=min(94,94*960/width(c,s,94,PX));u=.9+.1*back((t-q)/.12);c.save();c.translate(540,1462 if t<L[1]-.12 else 1556 if t>=L[6]-.12 else 1508);c.scale(u,u);text(c,s,0,0,z,(1,1,1),PX,stroke=22,sc=K);c.restore()
def frame(t):
    i=max(k for k in range(8) if t>=(L[k]-.12 if k else 0) );s=C.ImageSurface(C.FORMAT_RGB24,w,h);c=C.Context(s);c.set_antialias(C.ANTIALIAS_NONE);S[i](c,t)
    d=t-(L[i]-.12) if i else 9 # block wipe
    if d<.16:
        for y in range(16):
            for x in range(9):
                if (x*7+y*5)%10/10>d/.16:R(c,x*30,y*30,30,30,K)
    s.flush();b=np.frombuffer(s.get_data(),np.uint8).reshape(h,-1,4)[:,:w];im=cv2.resize(cv2.cvtColor(b,cv2.COLOR_BGRA2RGB),(W,H),interpolation=cv2.INTER_NEAREST)
    s,c=surf(im);caps(c,t);return out(s)
if __name__=='__main__':
    import shutil
    main(frame,DUR,'states1'+('' if CTA=='SUBSCRIBE' else '_fb'),lambda p:shutil.copy('states1_fx.wav',p))
