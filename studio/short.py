import json,math,sys,subprocess,random
import numpy as np,cv2,cairocffi as C
from multiprocessing import Pool
W,H,FPS,DUR=1080,1920,30,25.0
SEA,LAND,BORD=(.055,.21,.25),(.91,.865,.765),(.70,.63,.51)
RED,YEL,INK,CREAM,BLUE=(1,.35,.21),(1,.79,.24),(.05,.10,.12),(.985,.96,.90),(.13,.55,.86)
SEG=[(0,None),(1.70,'Canada'),(4.42,'Switzerland'),(7.98,'Iceland'),(13.15,'Chile'),(16.28,'Pakistan'),(19.20,'United States of America'),(21.9,None)]
HEAD={'Canada':('CANADA','more lakes than anyone'),'Switzerland':('SWITZERLAND','a bunker spot for everyone'),'Iceland':('ICELAND','powered by water + volcanoes'),'Chile':('CHILE','the copper giant'),'Pakistan':('PAKISTAN','home of the giants'),'United States of America':('USA','most airports on Earth')}
def merc(lon,lat):
    lat=np.clip(lat,-80,83.5);return np.radians(lon),-np.log(np.tan(np.pi/4+np.radians(lat)/2))
P=[]
for f in json.load(open('world.json'))['features']:
    n=f['properties']['name']
    if n=='Antarctica':continue
    g=f['geometry'];polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in polys:
        a=np.array(p[0],float);a[:,0]=np.degrees(np.unwrap(np.radians(a[:,0])));x,y=merc(a[:,0],a[:,1]);q=np.stack([x,y],1);P.append((n,q,q.min(0),q.max(0)))
def cam(lon,lat,s,sy=700,sx=540):
    x,y=merc(np.array(lon),np.array(lat));return (float(x)-(sx-540)/s,float(y)-(sy-700)/s,s)
CAM=[cam(5,28,190,800),cam(-96,60,520,770),cam(8.2,46.8,9000),cam(-18.8,64.9,3700),cam(-71,-39,830,790,330),cam(69.3,30.7,1850,685),cam(-97,39,960),cam(5,28,190,760)]
def ease(t):t=min(1,max(0,t));return t*t*t*(t*(6*t-15)+10)
def back(t):
    t=min(1,max(0,t));return 1+2.4*(t-1)**3+1.4*(t-1)**2
def camera(t):
    i=max(k for k,s in enumerate(SEG) if t>=s[0]-.3)
    if i==0:x,y,s=CAM[0];return x+.05*t,y,s*(1+.03*t)
    a,b=CAM[i-1],CAM[i];u=ease((t-SEG[i][0]+.3)/.75)
    d=math.hypot(a[0]-b[0],a[1]-b[1]);ls=math.log(a[2])*(1-u)+math.log(b[2])*u
    far=math.log(900/max(d,.3));dip=max(0,min(math.log(a[2]),math.log(b[2]))-far)*.55
    s=math.exp(ls-dip*math.sin(math.pi*u))
    return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,s*(1+.012*max(0,t-SEG[i][0]))
def inside(name,n,seed,box):
    r=random.Random(seed);ps=[p for p in P if p[0]==name];cs=[(p[1]*10000).astype(np.float32).reshape(-1,1,2) for p in ps];o=[]
    while len(o)<n:
        x,y=merc(np.array(r.uniform(box[0],box[1])),np.array(r.uniform(box[2],box[3])));x=float(x);y=float(y)
        if any(cv2.pointPolygonTest(c,(x*10000,y*10000),False)>0 for c in cs):o.append((x,y,r.random(),r.random()))
    return o
LAKES=inside('Canada',420,1,(-138,-56,44,72));AIR=inside('United States of America',1100,2,(-124,-68,25,49))
WD=[(float(a),float(b),c) for a,b,c in (w.split(' ',2) for w in open('words.txt').read().strip().split('|'))]
GR=[];cur=[]
for w in WD:
    cur.append(w)
    if len(cur)==3 or w[2][-1] in '.?':GR.append(cur);cur=[]
def font(c,z,f='Anton'):c.select_font_face(f);c.set_font_size(z)
def text(c,s,x,y,z,col,f='Anton',al=.5,stroke=0,sc=INK):
    font(c,z,f);w=c.text_extents(s)[4];c.move_to(x-w*al,y);c.text_path(s)
    if stroke:c.set_source_rgb(*sc);c.set_line_width(stroke);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgb(*col);c.fill();return w
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def card(c,y,h,u):
    off=(1-back(u))*90;c.save();c.translate(0,off)
    rr(c,98,y+10,900,h,26);c.set_source_rgba(0,0,0,.35);c.fill();rr(c,90,y,900,h,26);c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
def frame(t):
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_source_rgb(*SEA);c.paint()
    cx,cy,s=camera(t);i=max(k for k,q in enumerate(SEG) if t>=q[0]);name=SEG[i][1];dt=t-SEG[i][0]
    X=lambda x,y:((x-cx)*s+540,(y-cy)*s+700)
    c.set_source_rgba(1,1,1,.06);c.set_line_width(2)
    step=30 if s<400 else 10 if s<2000 else 2
    for g in range(-180,181,step):
        x=X(math.radians(g),0)[0]
        if 0<=x<=W:c.move_to(x,0);c.line_to(x,H);c.stroke()
        if abs(g)<80:
            y=X(0,float(merc(0,np.array(float(g)))[1]))[1]
            if 0<=y<=H:c.move_to(0,y);c.line_to(W,y);c.stroke()
    hi=[]
    def path(q):
        z=(q-(cx,cy))*s+(540,700)
        k=np.round(z/1.5);m=np.ones(len(z),bool);m[1:]=np.any(k[1:]!=k[:-1],1);z=z[m]
        if len(z)<3:return False
        c.move_to(*z[0])
        for a in z[1:].tolist():c.line_to(*a)
        c.close_path();return True
    c.set_line_join(C.LINE_JOIN_ROUND)
    for n,q,lo,hh in P:
        a=X(*lo);b=X(*hh)
        if b[0]<0 or b[1]<0 or a[0]>W or a[1]>H:continue
        if n==name:hi.append(q);continue
        if path(q):c.set_source_rgb(*LAND);c.fill_preserve();c.set_source_rgb(*BORD);c.set_line_width(2);c.stroke()
    if hi:
        u=ease(dt/.3);c.save();c.translate(10*u,14*u)
        for q in hi:path(q)
        c.set_source_rgba(0,0,0,.35);c.fill();c.restore()
        for q in hi:path(q)
        c.set_source_rgb(*[LAND[k]*(1-u)+RED[k]*u for k in range(3)]);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    if name=='Canada':
        for x,y,r,z in LAKES:
            u=back((dt-.5-r*1.3)/.25)
            if dt>.5+r*1.3:
                a,b=X(x,y);c.save();c.translate(a,b);c.rotate(z*3);c.scale(1.5,.8);c.arc(0,0,(4+7*z)*u,0,7);c.restore();c.set_source_rgb(*BLUE);c.fill()
    if name=='United States of America':
        k=0
        for x,y,r,z in AIR:
            if dt>.3+r*1.3:
                a,b=X(x,y);u=min(1,(dt-.3-r*1.3)/.2);c.arc(a,b,3.6+6*(1-u),0,7);c.set_source_rgb(*(YEL if z>.2 else CREAM));c.fill()
    # panels
    if name=='Canada' and dt>.7:
        card(c,1010,200,(dt-.7)/.35);n=int(879800*ease((dt-.7)/1.3)/100)*100
        text(c,f'{n:,}',540,1125,110,RED);text(c,'lakes bigger than 0.1 sq km',540,1180,38,INK,'Poppins');c.restore()
    if name=='Switzerland' and dt>.7:
        card(c,985,270,(dt-.7)/.35);k=0;fill=(dt-1.0)/1.7
        for r in range(3):
            for q in range(20):
                x=140+q*42;y=1024+r*54;on=(r*20+q)/60<fill;c.arc(x,y,8,0,7);c.new_sub_path();rr(c,x-11,y+11,22,28,9)
                c.set_source_rgb(*(RED if on else (.80,.76,.68)));c.fill()
        text(c,'370,000+ shelters',540,1236,46,INK);c.restore()
    if name=='Iceland':
        a,b=X(*[float(v) for v in merc(np.array(-18.6),np.array(64.75))])
        c.move_to(a-95,b+75);c.line_to(a-24,b-45);c.line_to(a+24,b-45);c.line_to(a+95,b+75);c.close_path();c.set_source_rgb(*INK);c.fill()
        if t>12.0:
            for k in range(46):
                r=random.Random(k);p=((t-12.0)*1.3+r.random())%1
                if (t-12.0)*1.3+r.random()*.2<p:continue
                vx=r.uniform(-120,120);x=a+vx*p;y=b-45-330*p*(1-.75*p)*r.uniform(.6,1.1);c.arc(x,y,11*(1-p)+3,0,7);c.set_source_rgb(*(YEL if k%2 else CREAM));c.fill()
            c.move_to(a-24,b-45);c.line_to(a+24,b-45);c.line_to(a+12,b+20);c.line_to(a,b-5);c.line_to(a-14,b+40);c.close_path();c.set_source_rgb(*YEL);c.fill()
        if dt>1.5:
            card(c,1010,235,(dt-1.5)/.35);hy=ease((t-10.6)/.6);ge=ease((t-12.1)/.6)
            rr(c,130,1050,820,80,14);c.set_source_rgb(.85,.81,.73);c.fill()
            if hy>.03:c.rectangle(130,1050,574*hy,80);c.set_source_rgb(*BLUE);c.fill()
            if ge>.03:c.rectangle(704,1050,246*ge,80);c.set_source_rgb(*RED);c.fill()
            if hy>.9:text(c,'~70%',417,1112,58,CREAM);text(c,'rivers',417,1195,46,INK)
            if ge>.9:text(c,'~30%',827,1112,58,CREAM);text(c,'volcanic heat',827,1195,46,INK)
            c.restore()
    if name=='Chile' and dt>.5:
        u=back((dt-.5)/.4);x,y=735,760;c.save();c.translate(x,y);c.scale(u,u);c.arc(8,12,205,0,7);c.set_source_rgba(0,0,0,.35);c.fill()
        c.arc(0,0,205,0,7);c.set_source_rgb(.93,.90,.83);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
        w=ease((dt-1.3)/.7)*.24*2*math.pi
        if w>.02:c.move_to(0,0);c.arc(0,0,205,-math.pi/2,-math.pi/2+w);c.close_path();c.set_source_rgb(.80,.42,.20);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
        text(c,f'{round(w/2/math.pi*100)}%',-20,125,120,INK);c.restore();text(c,"of the world's mined copper",735,1030,38,CREAM,'Poppins')
    if name=='Pakistan' and dt>.6:
        card(c,960,310,(dt-.6)/.3)
        for k,(n,h) in enumerate([('K2',8611),('Nanga Parbat',8126),('Gasherbrum I',8080),('Broad Peak',8051),('Gasherbrum II',8034)]):
            u=back((dt-.85-k*.17)/.3) if dt>.85+k*.17 else 0
            x=180+k*180;g=1200;hh=(105+(h-8000)*.13)*u
            if u>0:
                c.move_to(x-82,g);c.line_to(x,g-hh);c.line_to(x+82,g);c.close_path();c.set_source_rgb(*INK);c.fill()
                c.move_to(x-25,g-hh*.70);c.line_to(x,g-hh);c.line_to(x+25,g-hh*.70);c.line_to(x+8,g-hh*.62);c.line_to(x-6,g-hh*.74);c.close_path();c.set_source_rgb(1,1,1);c.fill()
                text(c,n,x,1230,21,INK,'Poppins');text(c,f'{h:,} m',x,1258,24,RED,'Poppins')
        c.restore()
    if name=='United States of America' and dt>.4:
        card(c,1010,200,(dt-.4)/.35);text(c,f'{int(16116*ease((dt-.4)/1.4)):,}',540,1125,110,RED);text(c,'airports and airfields',540,1180,38,INK,'Poppins');c.restore()
    # headers
    if name and dt>.12:
        u=back((dt-.12)/.3);a,b=HEAD[name];z=190 if len(a)<9 else 150
        c.save();c.translate(540,300);c.scale(u,u);text(c,a,0,0,z,CREAM,stroke=22);c.restore()
        if dt>.35:
            font(c,46,'Archivo Black');w=c.text_extents(b)[4];rr(c,540-w/2-26,335,w+52,74,12);c.set_source_rgb(*YEL);c.fill();text(c,b,540,388,46,INK,'Archivo Black')
    elif i==0:
        for k,(s2,col,t0) in enumerate([('EVERY COUNTRY',CREAM,-.3),('HAS A',CREAM,.1),('SUPERPOWER',YEL,.35)]):
            if t>t0:
                u=back((t-t0)/.25);c.save();c.translate(540,360+k*185);c.scale(u,u);text(c,s2,0,0,170,col,stroke=24);c.restore()
    elif i==7:
        for k,(s2,col,t0) in enumerate([("WHAT'S YOUR",CREAM,22.3),("COUNTRY'S",CREAM,22.7),('SUPERPOWER?',YEL,23.1)]):
            if t>t0:
                u=back((t-t0)/.25);c.save();c.translate(540,420+k*185);c.scale(u,u);text(c,s2,0,0,170,col,stroke=24);c.restore()
    if 1.7<t<21.75:
        g=[q for q in GR if q[0][0]<=t]
        if g:
            g=g[-1];font(c,68,'Archivo Black');ws=[c.text_extents(w[2])[4] for w in g];sp=24;x=540-(sum(ws)+sp*(len(g)-1))/2
            for w,l in zip(g,ws):text(c,w[2],x,1440,68,YEL if w[0]<=t<=w[1]+.06 else CREAM,'Archivo Black',0,16);x+=l+sp
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4);return cv2.add(cv2.cvtColor(a,cv2.COLOR_BGRA2RGB),GRAIN)
GRAIN=cv2.cvtColor(np.random.default_rng(3).integers(0,9,(H,W),np.uint8),cv2.COLOR_GRAY2RGB)
def fb(i):return frame(i/FPS).tobytes()
def audio():
    sr=44100;n=int(sr*DUR);o=np.zeros(n);r=np.random.default_rng(1)
    def add(t,x):
        k=int(t*sr);x=x[:n-k];o[k:k+len(x)]+=x
    b=60/104;ts=np.arange(int(sr*.6))/sr
    pl=lambda f:np.sin(2*np.pi*f*ts+1.5*np.exp(-ts*14)*np.sin(4*np.pi*f*ts))*np.exp(-ts*7)
    ch=[[220,261.6,329.6,392],[174.6,220,261.6,329.6],[130.8,196,261.6,329.6],[196,246.9,293.7,392]]
    k=0;t=0
    while t<DUR-.7:
        c=ch[(k//8)%4]
        if k%8 in(0,3,6):add(t,.20*pl(c[0]/2))
        add(t,.075*pl(c[[0,2,1,3,2,1,3,2][k%8]]*2))
        if k%4==0:add(t,.32*np.sin(2*np.pi*(48*ts+9*(1-np.exp(-ts*30))))*np.exp(-ts*13))
        if k%2:add(t,.035*r.standard_normal(2600)*np.exp(-np.arange(2600)/500))
        k+=1;t+=b/2
    for s,_ in SEG[1:]:
        m=int(sr*.55);x=np.diff(r.standard_normal(m+1));x=np.convolve(x,np.ones(6)/6,'same');add(s-.3,.35*x*np.sin(np.pi*np.arange(m)/m)**3)
    o*=np.minimum(1,(DUR-np.arange(n)/sr)/.8);o=o/np.abs(o).max()*.6
    import wave
    w=wave.open('music.wav','wb');w.setparams((1,2,sr,n,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
if __name__=='__main__':
    if sys.argv[1]=='still':
        th=[cv2.resize(frame(float(t)),(432,768),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]
        m=len(th)//2;cv2.imwrite('sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(th[:m]),np.hstack(th[m:])]),cv2.COLOR_RGB2BGR))
    else:
        audio();p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i music.wav -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out.mp4'.split(),stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for b in pool.imap(fb,range(int(FPS*DUR)),4):p.stdin.write(b)
        p.stdin.close();p.wait()
