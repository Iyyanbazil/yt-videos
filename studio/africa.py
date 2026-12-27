"""Which US state is closest to Africa? Short: flat map quiz that folds into a globe."""
from kit import *
from scipy.interpolate import griddata
T=json.load(open('africa.json'));DUR=round(T[-1]['e']+.75,2);L=[r['t'] for r in T]
cap=lambda i,s:next(q for q,x in T[i]['cap'] if x.startswith(s))
NAVY,CREAM,YEL,RED,GRN,INK=(.07,.07,.20),(1,.97,.90),(1,.80,.20),(1,.30,.32),(.20,.88,.55),(.07,.07,.20)
TW,TH=8192,4096
OC,LANDC,USC,AFC=(.22,.35,.80),(.62,.68,.90),(.93,.94,1),(1,.62,.25)
def rings(f):
    g=f['geometry'];return [] if not g else ([g['coordinates']] if g['type']=='Polygon' else g['coordinates'])
AF={f['properties']['name'] for f in json.load(open('world.json'))['features'] if (lambda q:-20<q[0]<52 and -36<q[1]<37.5)(np.concatenate([np.array(p[0],float) for p in rings(f)]).mean(0)) and f['properties']['name'] not in('France','Spain','Greece','Cyprus','Lebanon','Israel','Palestine','Jordan','Syria','Iraq','Saudi Arabia','Yemen','Oman','Qatar','Bahrain','Kuwait','United Arab Emirates','Iran','Italy','Malta','Portugal','Turkey','N. Cyprus','Mauritius','Seychelles','Br. Indian Ocean Ter.')}
def texture(hl):
    s=C.ImageSurface(C.FORMAT_RGB24,TW,TH);c=C.Context(s);c.set_source_rgb(*OC);c.paint();c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgba(1,1,1,.13);c.set_line_width(3)
    for k in range(0,360,15):c.move_to(k/360*TW,0);c.line_to(k/360*TW,TH);c.stroke()
    for k in range(0,180,15):c.move_to(0,k/180*TH);c.line_to(TW,k/180*TH);c.stroke()
    def path(p,wrap=True):
        for r in p:
            a=np.array(r,float);lo=np.degrees(np.unwrap(np.radians(a[:,0]))) if wrap else a[:,0];y=(90-a[:,1])/180*TH
            for o in((-360,0,360) if wrap and (lo.min()<-180 or lo.max()>180) else (0,)):
                x=(lo+o+180)/360*TW;c.move_to(x[0],y[0])
                for q in zip(x[1:],y[1:]):c.line_to(*q)
                c.close_path()
    for f in json.load(open('world.json'))['features']:
        n=f['properties']['name']
        for p in rings(f):
            path(p,n!='Antarctica');col=AFC if n in AF else LANDC;c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*(col if n in AF else (.45,.52,.80)));c.set_line_width(2);c.stroke()
    for f in json.load(open('states.json'))['features']:
        n=f['properties']['name']
        for p in rings(f):path(p);c.set_source_rgb(*hl.get(n,USC));c.fill_preserve();c.set_source_rgb(.50,.56,.82);c.set_line_width(2.2);c.stroke()
    s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(TH,TW,4),cv2.COLOR_BGRA2RGB)
TEX=[texture(h) for h in({}, {'Florida':RED}, {'North Carolina':RED}, {'Maine':GRN}, {'Maine':GRN,'Florida':RED}, {'Florida':RED,'Pennsylvania':YEL}, {'South Carolina':YEL,'Maine':GRN})]
def tex(t):
    if t<L[1]:return 0
    if t<L[2]:return 1
    if t<L[3]:return 2
    if t<L[5]:return 3
    if t<L[7]:return 4
    if t<L[8]:return 5
    if t<L[9]:return 4
    if t<cap(9,'with'):return 3
    return 6
ME,MO=(-66.95,44.815),(-9.27,32.55);FL,CB=(-80.035,26.80),(-17.05,21.0);PIT=(-80.0,40.44);CH=(-79.93,32.78)
# time, center lon, lat, radius px, screen y of centre
KEY=[(0,-45,31,620,860),(L[3]-.1,-45,31,640,860),(L[3]+.9,-58,42,900,900),(L[4]-.1,-56,42,930,900),(L[4]+.8,-38,40,900,880),(L[5]-.1,-38,39,920,880),(L[5]+.8,-47,33,900,880),(L[6]-.1,-47,33,910,880),(L[6]+.8,-75,36.5,1950,900),(L[8]+2.2,-74,36.5,2050,900),(L[9]-.05,-73.5,36.5,2050,900),(L[9]+1.1,-42,36,900,880),(L[10]-.1,-40,36,930,880),(L[10]+1,-52,30,560,1000),(DUR+1,-10,25,560,1000)]
def cam(t):
    for a,b in zip(KEY,KEY[1:]):
        if t<b[0]:
            u=(t-a[0])/(b[0]-a[0]);u=u if b[0]-a[0]>1.6 else ease(u);r=[lerp(x,y,u) for x,y in zip(a[1:],b[1:])];r[2]=math.exp(lerp(math.log(a[3]),math.log(b[3]),u));return r
    return list(KEY[-1][1:])
fold=lambda t:ease((t-(L[3]-.15))/1.05)
KF=1/math.radians(1)/1.0
def fwd(lon,lat,t):
    """lon/lat -> screen x,y,visible ; blends flat map into globe"""
    lon=np.asarray(lon,float);lat=np.asarray(lat,float);l0,p0,R,sy=cam(t);u=fold(t)
    a=np.radians(lon-l0);p=np.radians(lat);q=math.radians(p0)
    gx=np.cos(p)*np.sin(a);gy=math.cos(q)*np.sin(p)-math.sin(q)*np.cos(p)*np.cos(a);gz=math.sin(q)*np.sin(p)+math.cos(q)*np.cos(p)*np.cos(a)
    fx=a*.80;fy=np.radians(lat-p0)*.95
    return 540+R*lerp(fx,gx,u),sy-R*lerp(fy,gy,u),(gz>0)|(u<.02)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
STAR=np.random.default_rng(4);SX=STAR.uniform(0,W,170);SY=STAR.uniform(0,H,170);SR=STAR.uniform(1,3.4,170)
SH=np.zeros
def world(t):
    l0,p0,R,sy=cam(t);u=fold(t);tx=TEX[tex(t)]
    if u<=0 :
        lon=l0+np.degrees((xx-540)/R/.80);lat=p0-np.degrees((yy-sy)/R/.95);al=(np.abs(lat)<89.5)
        im=cv2.remap(tx,(((lon+180)%360)/360*TW).astype(np.float32),((90-lat)/180*TH).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return im,al.astype(np.float32),None
    if u<1:
        lo,la=np.meshgrid(np.arange(-90,91,3.)+l0,np.clip(np.arange(-90,91,3.),-89.9,89.9))
        a=np.radians(lo-l0);p=np.radians(la);q=math.radians(p0);gz=math.sin(q)*np.sin(p)+math.cos(q)*np.cos(p)*np.cos(a);k=gz>-.02
        X,Y,_=fwd(lo[k],la[k],t);s=8;gy,gx=np.mgrid[0:H//s+1,0:W//s+1]*float(s)
        m=griddata((X,Y),np.stack([lo[k],la[k]],1),(gx,gy),method='linear');ok=np.isfinite(m[...,0]).astype(np.float32);m=np.nan_to_num(m).astype(np.float32)
        M=np.array([[s,0,0],[0,s,0]],np.float32);m=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);al=np.zeros((H,W),np.uint8);cv2.fillPoly(al,[cv2.convexHull(np.stack([X,Y],1).astype(np.float32)).astype(np.int32)],255,cv2.LINE_AA);al=cv2.erode(al,np.ones((9,9))).astype(np.float32)/255
        im=cv2.remap(tx,((m[...,0]+180)%360/360*TW).astype(np.float32),((90-m[...,1])/180*TH).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return im,al,None
    X=(xx-540)/R;Y=(sy-yy)/R;rr_=X*X+Y*Y;z=np.sqrt(np.clip(1-rr_,0,1));q=math.radians(p0)
    la=np.arcsin(np.clip(Y*math.cos(q)+z*math.sin(q),-1,1));lo=np.arctan2(X,z*math.cos(q)-Y*math.sin(q))
    lo=(np.degrees(lo)+l0+180)%360/360*TW;la=(90-np.degrees(la))/180*TH
    if R>1.0:im=cv2.remap(tx,lo.astype(np.float32),la.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    al=np.clip((1-np.sqrt(rr_))*R+.5,0,1);shd=np.clip(.55+.5*z+.14*(Y-X),.4,1.08);return im,al,shd
def gc(a,b,n=90):
    v=[np.array([math.cos(math.radians(q[1]))*math.cos(math.radians(q[0])),math.cos(math.radians(q[1]))*math.sin(math.radians(q[0])),math.sin(math.radians(q[1]))]) for q in(a,b)]
    w=math.acos(v[0]@v[1]);s=np.linspace(0,1,n)[:,None];p=(np.sin((1-s)*w)*v[0]+np.sin(s*w)*v[1])/math.sin(w);return np.degrees(np.arctan2(p[:,1],p[:,0])),np.degrees(np.arcsin(p[:,2]))
def line(c,lon,lat,t,u,col,w=11,dash=None,lift=0):
    n=max(2,int(len(lon)*u));x,y,v=fwd(lon[:n],lat[:n],t)
    if lift:
        l0,p0,R,sy=cam(t);h=1+lift*np.sin(np.linspace(0,1,len(lon))[:n]*np.pi);x=540+(x-540)*h;y=sy+(y-sy)*h-lift*R*.55*np.sin(np.linspace(0,1,len(lon))[:n]*np.pi)
    for ww,cc in((w+9,INK),(w,col)):
        c.move_to(x[0],y[0])
        for a,b in zip(x[1:],y[1:]):c.line_to(a,b)
        c.set_source_rgb(*cc);c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_dash(dash or []);c.stroke();c.set_dash([])
    return x[-1],y[-1]
def dot(c,p,t,col,r=16):
    x,y,_=fwd(p[0],p[1],t);c.arc(x,y,r,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();return float(x),float(y)
def pill(c,s,x,y,z,col,u,tc=INK,f='Archivo Black'):
    if u<=0:return
    q=back(u);w=width(c,s,z,f);x=min(max(x,w/2+60),W-w/2-60);c.save();c.translate(x,y);c.scale(q,q);rr(c,-w/2-26,-z*.78,w+52,z*1.42,z*.4);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();text(c,s,0,z*.3,z,tc,f);c.restore()
def cross(c,x,y,u,r=120):
    if u<=0:return
    q=back(u);c.save();c.translate(x,y);c.scale(q,q);c.set_line_cap(C.LINE_CAP_ROUND)
    for w,col in((58,INK),(38,RED)):
        for s in(1,-1):c.move_to(-r,-r*s);c.line_to(r,r*s)
        c.set_line_width(w);c.set_source_rgb(*col);c.stroke()
    c.restore()
def head(c,s1,s2,q,t,col=YEL):
    pop(c,s1,540,300,min(190,190*980/width(c,s1,190)),CREAM,(t-q)/.22+.2,stroke=26,sc=INK)
    if s2:pill(c,s2,540,385,56,col,(t-q-.2)/.25)
def frame(t):
    im,al,shd=world(t);bg=np.empty((H,W,3),np.float32);bg[:]=np.array(NAVY)*255
    f=im.astype(np.float32)
    if shd is not None:
        l0,p0,R,sy=cam(t);d=np.sqrt((xx-540)**2+(yy-sy)**2)-R;gl=np.exp(-np.clip(d,0,None)/60)[...,None]*.5;bg=bg*(1-gl)+np.array([110,150,255])*gl;f=f*shd[...,None]
    im=np.clip(bg*(1-al[...,None])+f*al[...,None],0,255).astype(np.uint8)
    s,c=surf(im)
    if fold(t)>0:
        for x,y,r in zip(SX,SY,SR):
            if al[int(y),int(x)]<.01:c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.75);c.fill()
    if t<L[3]-.1:
        g=c;pat=C.LinearGradient(0,0,0,760);pat.add_color_stop_rgba(0,*NAVY,.92);pat.add_color_stop_rgba(.6,*NAVY,.55);pat.add_color_stop_rgba(1,*NAVY,0);c.set_source(pat);c.rectangle(0,0,W,760);c.fill()
    if t<L[1]-.03:
        pop(c,'WHICH US STATE',540,270,158,CREAM,1,stroke=22,sc=INK);pop(c,'IS CLOSEST TO',540,430,150,CREAM,.75+t/.3,stroke=22,sc=INK);pop(c,'AFRICA?',540,620,210,YEL,.55+t/.3,stroke=26,sc=INK)
        x,y,_=fwd(-45,24,t);b=1+.08*math.sin(t*9);c.save();c.translate(x,y+20);c.scale(b,b);text(c,'?',0,90,260,YEL,stroke=26,sc=INK);c.restore()
    elif t<L[2]-.03:
        head(c,'FLORIDA?',None,L[1],t);n=cap(1,'Nope');x,y=dot(c,FL,t,RED)
        line(c,np.linspace(FL[0],CB[0],60),np.linspace(FL[1],CB[1],60),t,ease((t-L[1]-.1)/.5),YEL,9,[2,26]);cross(c,540,1130,(t-n)/.2)
    elif t<L[3]-.12:
        head(c,'N. CAROLINA?',None,L[2],t);w=cap(2,'Warmer');n=cap(2,'but');p=(-75.5,35.3);dot(c,p,t,RED);line(c,np.linspace(p[0],-17,60),np.linspace(p[1],24,60),t,ease((t-L[2]-.1)/.5),YEL,9,[2,26])
        if t<n:pill(c,'WARMER...',540,430,62,YEL,(t-w)/.2)
        cross(c,540,1130,(t-n)/.2)
    elif t<L[4]-.1:
        head(c,'MAINE!',"it's really Maine",L[3]+.1,t,GRN);x,y,_=fwd(-69,45.3,t)
        for k in range(3):
            q=((t-L[3])*.9+k/3)%1;c.arc(x,y,60+170*q,0,7);c.set_source_rgba(*GRN,(1-q)*ease((t-L[3]-.5)/.4));c.set_line_width(10);c.stroke()
        for k in range(26): # snow over Maine
            r=np.random.default_rng(k);q=((t-L[3])*.5+r.random())%1;c.arc(x+r.uniform(-170,170)+20*math.sin(t*2+k),y-190+360*q,r.uniform(4,9),0,7);c.set_source_rgba(1,1,1,math.sin(q*3.14)*ease((t-cap(3,'lobster'))/.4));c.fill()
    elif t<L[6]-.05:
        b=t>=L[5]-.05
        if not b:
            head(c,f'{int(3150*ease((t-L[4]-.3)/2)/10)*10:,} MILES','Quoddy Head to Morocco',L[4],t,GRN)
        else:
            q=cap(5,'more');head(c,'ABOUT 4,000' if t>q else 'AND FLORIDA?','miles from Florida' if t>q else None,q if t>q else L[5],t,RED)
        ga=gc(ME,MO);line(c,*ga,t,ease((t-L[4]-.3)/1.7),GRN,lift=.05);x,y=dot(c,ME,t,GRN)
        pill(c,'MAINE',x-10,y-70,46,GRN,(t-L[4]-.1)/.25)
        if t>L[4]+1.9:X,Y=dot(c,MO,t,GRN);pill(c,'MOROCCO',X-60,Y-150 if b else Y-150,42,AFC,(t-L[4]-1.9)/.25)
        if b:
            gb=gc(FL,CB);line(c,*gb,t,ease((t-L[5]-.5)/1.6),RED,lift=.03);x,y=dot(c,FL,t,RED);pill(c,'FLORIDA',x+60,y+75,46,RED,(t-L[5]-.2)/.25,CREAM)
            if t>L[5]+2:dot(c,CB,t,RED)
    elif t<L[9]-.05:
        if t<L[7]-.05:
            head(c,'THE COAST LEANS',None,L[6]+.7,t);q=cap(6,'It leans')
            straight=ease((t-cap(6,"doesn't"))/.5) if t>cap(6,"doesn't") else 0
            if straight and t<q:line(c,np.full(40,-80.03),np.linspace(26.8,45,40),t,straight,RED,12,[4,30])
            if t>=q-.1:
                co=np.array([FL,(-80.4,28.3),(-81.2,30.6),(-79.4,33),(-76.2,34.7),(-75.3,36.8),(-73.9,39.4),(-71.6,41.0),(-69.7,41.7),(-69.4,43.7),ME]);k=np.linspace(0,10,80);line(c,np.interp(k,range(11),co[:,0]),np.interp(k,range(11),co[:,1]),t,ease((t-q+.1)/.6),YEL,16)
        elif t<L[8]-.05:
            head(c,'SAME LONGITUDE',"Florida's beaches + Pittsburgh",L[7]+.2,t);line(c,np.full(40,-80.03),np.linspace(26.8,40.44,40),t,ease((t-L[7]-.4)/1.2),YEL,12,[4,30])
            x,y=dot(c,FL,t,RED);pill(c,'FLORIDA',x+190,y+10,46,RED,(t-L[7])/.25,CREAM)
            q=cap(7,'Pittsburgh')
            if t>q-.3:x,y=dot(c,PIT,t,YEL);pill(c,'PITTSBURGH',x-60,y-75,46,YEL,(t-q+.3)/.25)
        else:
            head(c,'13° FARTHER EAST',None,L[8]+.1,t);line(c,np.full(40,-80.03),np.linspace(26.8,46,40),t,1,RED,9,[4,26]);line(c,np.full(40,-66.95),np.linspace(26.8,44.8,40),t,ease((t-L[8]-.2)/.6),GRN,9,[4,26])
            x,y=line(c,np.linspace(-80.03,-67.3,40),np.full(40,31.5),t,ease((t-cap(8,'13'))/.7),YEL,16);u=(t-cap(8,'13')-.3)/.2
            if u>0:
                c.move_to(x+26,y-4);c.line_to(x-22,y-36);c.line_to(x-18,y+30);c.close_path();c.set_source_rgb(*YEL);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
            a,b=dot(c,FL,t,RED);pill(c,'FLORIDA',a+110,b+80,42,RED,1,CREAM);a,b=dot(c,ME,t,GRN);pill(c,'MAINE',a-40,b-80,46,GRN,1)
    elif t<L[10]-.05:
        q=cap(9,'That');ga=gc(ME,MO)
        if t<q:head(c,'AFRICA REACHES UP',None,L[9],t)
        else:
            head(c,'SAME LATITUDE','Charleston + Morocco',q,t);line(c,np.linspace(CH[0],MO[0],80),np.linspace(CH[1],MO[1],80),t,ease((t-cap(9,'Morocco'))/1.3),YEL,12,[4,28])
        line(c,*ga,t,1,GRN,8,lift=.05);a,b=dot(c,ME,t,GRN);pill(c,'MAINE',a-10,b-70,42,GRN,1);a,b=dot(c,MO,t,AFC);pill(c,'MOROCCO',a-20,b-120,42,AFC,1)
        z=cap(9,'with')
        if t>z:a,b=dot(c,CH,t,YEL);pill(c,'CHARLESTON, SC',max(a+30,250),b+150,42,YEL,(t-z)/.25)
    else:
        pop(c,'YOUR FIRST',540,250,170,CREAM,(t-L[10])/.25,stroke=24,sc=INK);pop(c,'GUESS?',540,430,200,YEL,(t-L[10]-.25)/.25,stroke=26,sc=INK)
        line(c,*gc(ME,MO),t,1,GRN,8,lift=.05)
    captions(c,T,t,1440,84,CREAM,'Archivo Black',20,INK)
    return out(s)
def mus(p):music(p,DUR,116,[[261.6,329.6,392,440],[220,261.6,329.6,392],[174.6,220,261.6,349.2],[196,246.9,293.7,392]],'bounce',[L[1],L[2],L[3],L[4],L[5],L[6],L[9],L[10]],5)
if __name__=='__main__':main(frame,DUR,'africa',mus)
