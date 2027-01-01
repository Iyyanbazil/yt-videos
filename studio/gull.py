"""4 January 2027 Short: how far from the sea can you run? Comic-book chase, a seagull after a walking cone of fries."""
import os
from kit import *
T=json.load(open('gull.json'));L=[r['t'] for r in T];G=json.load(open('gull_geo.json'));DUR=28.4;BG='Bangers'
wd=lambda i,s:next(q for q,x in T[i]['w'] if x.startswith(s))
CTA=os.environ.get('CTA','SUBSCRIBE')
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
K=hx('1b1420');WH=(1,1,1);RD=hx('f0413c');YE=hx('ffd23f');OR=hx('ff9326');CR=hx('fff6df')
seg=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));ez=lambda t,a,b:ease(seg(t,a,b));S_=math.sin;PI=math.pi
def F(c,col,lw=8,a=1):
    c.set_source_rgba(*col,a);c.fill_preserve()
    if lw:c.set_source_rgb(*K);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    else:c.new_path()
def poly(c,p,col,lw=8,close=True):
    c.new_path()
    for q in p:c.line_to(*q)
    if close:c.close_path()
    F(c,col,lw)
def ell(c,x,y,a,b,col,lw=8,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(a,b);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();F(c,col,lw)
def line(c,p,col,lw):
    c.new_path();[c.line_to(*q) for q in p];c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*col);c.set_line_width(lw);c.stroke()
def limb(c,p,col,lw):line(c,p,K,lw+12);line(c,p,col,lw)
# ---------- characters
FR_=[(-80,62,-.20),(-58,96,-.10),(-36,74,-.05),(-14,112,.0),(10,84,.03),(32,104,.07),(54,72,.12),(76,92,.2)]
def cone(c,x,y,s,ph,run=1,mood='panic',look=-1,lost=False,sx=1):
    """walking paper cone of fries. feet at (x,y)"""
    c.save();c.translate(x,y);c.scale(s*sx,s);bob=-abs(S_(ph))*26*run
    for k in(0,1):
        q=ph+k*PI;hx_=-26+52*k
        if run>.05:fx,fy=hx_*.3+78*math.cos(q)*run,-max(0,S_(q))*58*run
        else:fx,fy=hx_*1.2,0
        kx,ky=(hx_+fx)/2+26*run,(-118+bob+fy)/2-10;limb(c,[(hx_,-120+bob),(kx,ky),(fx,fy-14)],hx('ffe2b8'),17);ell(c,fx+14,fy-12,32,17,RD,8)
    c.translate(0,bob);c.rotate(.10*run+.03*S_(ph*2)*run)
    wob=S_(ph*2)*7*run
    for i,(fx,h,r) in enumerate(FR_):
        if lost and i==5:continue
        c.save();c.translate(fx,-318);c.rotate(r+.02*S_(ph*2+i)*run);c.rectangle(-13,-h-wob*(i%2*2-1),26,h+40);F(c,YE if i%2 else hx('ffbe2e'),7);c.restore()
    B=[(-108,-330),(108,-330),(58,-100),(-58,-100)];poly(c,B,WH,0)
    c.save();c.new_path();[c.line_to(*q) for q in B];c.close_path();c.clip()
    for i in range(-2,3):poly(c,[(i*46-12,-340),(i*46+12,-340),(i*25+7,-90),(i*25-7,-90)],hx('27b3c4'),0)
    c.restore();poly(c,B,WH,0) if 0 else None;c.new_path();[c.line_to(*q) for q in B];c.close_path();c.set_source_rgb(*K);c.set_line_width(10);c.stroke()
    # arms
    for k in(-1,1):
        if mood=='panic':w=S_(ph*1.5+k)*30;p=[(k*84,-225),(k*138,-250+w*.5),(k*150,-320+w)]
        elif mood=='relief':p=[(k*84,-225),(k*130,-180),(k*96,-150)]
        else:p=[(k*84,-225),(k*140,-270),(k*128,-345)]
        limb(c,p,hx('ffe2b8'),15);ell(c,*p[-1],17,17,WH,7)
    bl=mood=='relief'
    for k in(-1,1):
        ell(c,k*36,-252,31,36 if mood!='shock' else 42,WH,7)
        if bl:c.new_path();c.arc(k*36,-262,20,.2*PI,.8*PI);c.set_source_rgb(*K);c.set_line_width(9);c.stroke()
        else:ell(c,k*36+look*12,-250,12 if mood!='shock' else 7,13 if mood!='shock' else 8,K,0)
    if bl:c.new_path();c.arc(0,-212,26,.1*PI,.9*PI);c.set_line_width(9);c.stroke()
    else:ell(c,0,-176,22,20+10*abs(S_(ph)),hx('7a1f2b'),7)
    if mood=='panic':
        for i in range(3):
            u=(ph*.35+i*.33)%1;ell(c,-120-70*u,-330-60*u+110*u*u,9*(1-u)+3,12*(1-u)+3,hx('8be0ff'),4)
    c.restore()
def gull(c,x,y,s,ph,rot=0,mode='fly',beak=0,sx=1,fry=False,hat=False,squash=0):
    """faces right. fly: wings flap. stand: feet at (x,y)"""
    c.save();c.translate(x,y);c.scale(s*sx*(1+squash*.3),s*(1-squash*.35));c.rotate(rot);GY=hx('a9b8c6')
    if mode=='stand':
        for k in(-22,18):line(c,[(k,-52),(k,0)],K,18);line(c,[(k,-52),(k,-3)],OR,8);poly(c,[(k-6,-4),(k+34,0),(k-10,4)],OR,6)
        c.translate(0,-120)
    def wing(far):
        f=S_(ph-(.25 if far else 0));tip=(-120+(30 if far else 0),-210*f-20);el=(-10+(20 if far else 0),-120*f-25);col=hx('8d9dae') if far else GY
        c.new_path();c.move_to(48,-22);c.curve_to(40,el[1]-20,el[0],el[1]-30,tip[0],tip[1]);c.curve_to(el[0]-60,el[1]+38,-60,10,-44,14);c.close_path();F(c,col,9)
        q=.62;m=(lerp(el[0],tip[0],q)-10,lerp(el[1],tip[1],q)-16);poly(c,[tip,(m[0]+20,m[1]+4),(m[0]-16,m[1]+34)],K,5)
    if mode=='fly':
        wing(True)
        for k in(0,14):line(c,[(-60,34),(-118,52+k)],K,14);line(c,[(-60,34),(-118,52+k)],OR,6)
    poly(c,[(-96,-18),(-172,-14),(-176,8),(-158,22),(-90,30)],WH,9)
    c.new_path();c.move_to(-112,4);c.curve_to(-80,-62,60,-74,112,-20);c.curve_to(120,40,20,82,-50,56);c.curve_to(-90,42,-112,22,-112,4);c.close_path();F(c,WH,9)
    # head + beak
    c.save();c.translate(112,-42);c.rotate(.05*S_(ph*2) if mode=='fly' else 0);o=.1+.5*beak
    c.save();c.translate(38,12);c.rotate(o*.8);poly(c,[(0,-4),(74,4),(70,16),(0,22)],hx('ff7a1a'),7);c.restore()
    c.save();c.translate(38,6);c.rotate(-o*.5);c.new_path();c.move_to(0,-20);c.curve_to(50,-26,92,-16,96,20);c.curve_to(84,10,60,8,0,10);c.close_path();F(c,OR,7);ell(c,70,0,7,6,RD,0)
    if fry:c.save();c.translate(78,22);c.rotate(1.2);c.rectangle(-12,-60,24,120);F(c,YE,7);c.restore()
    c.restore()
    ell(c,0,0,54,50,WH,9);c.new_path();c.arc(0,0,46,.55*PI,.95*PI);c.set_source_rgb(*K);c.set_line_width(0);c.new_path()
    ell(c,16,-8,20,20,YE,7);ell(c,22,-7,8,9,K,0);line(c,[(-10,-36),(40,-22)],K,11)
    if hat:
        ell(c,-4,-44,76,15,hx('e8b45a'),8,-.12);c.new_path();c.move_to(-44,-46);c.curve_to(-40,-112,26,-116,36,-54);c.close_path();F(c,hx('f2c66d'),8);line(c,[(-42,-54),(34,-62)],RD,10)
    c.restore()
    if mode=='fly':wing(False)
    else:c.new_path();c.move_to(56,-26);c.curve_to(10,-56,-60,-40,-150,2);c.curve_to(-90,34,10,44,56,-26);c.close_path();F(c,GY,9);poly(c,[(-150,2),(-104,-18),(-98,20)],K,4)
    c.restore()
# ---------- worlds
DOT=C.ImageSurface(C.FORMAT_A8,W,H);_d=C.Context(DOT);_d.set_source_rgba(0,0,0,1)
for j in range(0,60):
    for i in range(0,48):
        r=7.5*max(0,1-j/46)
        if r>.6:_d.new_path();_d.arc(i*24+(j%2)*12,j*21,r,0,2*PI);_d.fill()
GYY=1290
SKY=[('57cdf2','d9f7f4'),('8cc4ea','eef6e4'),('ff8a3c','ffe0a0'),('8f6fd0','ffd1a6'),('3f4b9c','f7b9b0')]
GR=['f6dc9a','7cc35a','d9562b','e0b347','d8b78c']
def rep(sc,gap,f,jit=0):
    k0=int(sc//gap)-1
    for k in range(k0,k0+int(W/gap)+4):f(k*gap-sc+jit*((k*37)%11-5)/5,k)
def sky(c,k,t):
    g=C.LinearGradient(0,0,0,GYY);a,b=SKY[k];g.add_color_stop_rgb(0,*hx(a));g.add_color_stop_rgb(1,*hx(b));c.set_source(g);c.paint()
    c.set_source_rgba(1,1,1,.16);c.mask_surface(DOT,0,0)
def cloud(c,x,y,s,col=WH):
    c.new_path()
    for dx,dy,r in((0,0,46),(54,-26,58),(116,-4,48),(58,14,50)):c.new_sub_path();c.arc(x+dx*s,y+dy*s,r*s,0,2*PI)
    c.set_source_rgb(*K);c.set_line_width(14);c.stroke_preserve();c.set_source_rgb(*col);c.set_fill_rule(C.FILL_RULE_WINDING);c.fill()
def hills(c,y,amp,wl,sc,col,lw=8,sharp=0):
    c.new_path();c.move_to(-20,GYY+30)
    for x in range(-20,W+30,10):
        u=(x+sc)/wl;v=(S_(u*2*PI)+.5*S_(u*2*PI*1.7+1)) if not sharp else 1.6*abs(((u*1.0)%1)*2-1)+.7*abs(((u*2.3+.3)%1)*2-1)-1.1
        c.line_to(x,y-amp*v)
    c.line_to(W+20,GYY+30);c.close_path();F(c,hx(col),lw)
def ground(c,k,sc):
    c.rectangle(-20,GYY,W+40,H-GYY+20);F(c,hx(GR[k]),10);d=tuple(v*.82 for v in hx(GR[k]))
    rep(sc,260,lambda x,i:line(c,[(x,GYY+52+(i%3)*18),(x+90,GYY+52+(i%3)*18)],d,9))
    rep(sc*1.25,420,lambda x,i:ell(c,x,1640+(i%3)*60,60,16,d,0));rep(sc*1.4,560,lambda x,i:ell(c,x,1790+(i%2)*50,84,20,d,0))
def w0(c,t,sc):
    sky(c,0,t);c.new_path();c.arc(930,690,88,0,2*PI);F(c,YE,9);rep(t*30,560,lambda x,i:cloud(c,x,520+(i%2)*90,1))
    c.rectangle(-20,960,W+40,400);F(c,hx('1f8fc4'),9)
    for j in range(5):rep(sc*.12*(1+j*.3)+j*70,190,lambda x,i:line(c,[(x,1000+j*40),(x+34,990+j*40),(x+70,1000+j*40)],hx('bdf0fb'),7))
    def pier(x,i):
        if i%2:return
        for q in range(5):line(c,[(x+q*90,985),(x+q*90,1120)],K,12)
        c.rectangle(x-20,962,420,24);F(c,hx('b9784a'),8);poly(c,[(x+60,962),(x+60,880),(x+170,820),(x+280,880),(x+280,962)],hx('ff7fa0'),8);poly(c,[(x+40,884),(x+170,810),(x+300,884)],WH,8)
    rep(sc*.2+100,700,pier)
    ground(c,0,sc)
    def hut(x,i):
        col=[RD,hx('2fb6a8'),YE,hx('6d7df0')][i%4];c.rectangle(x,1130,150,165);F(c,WH,9)
        for q in range(3):c.rectangle(x+8+q*50,1134,25,157);F(c,col,0)
        poly(c,[(x-16,1136),(x+75,1050),(x+166,1136)],col,9);c.rectangle(x+52,1200,46,92);F(c,CR,7)
    rep(sc*.45,300,hut)
def w1(c,t,sc):
    sky(c,1,t);rep(t*40,430,lambda x,i:cloud(c,x,480+(i%3)*80,1.1,hx('f4f8fb')));hills(c,1010,46,760,sc*.1,'a7d48c');hills(c,1090,52,560,sc*.22,'8ccb69')
    def farm(x,i):
        if i%2:ell(c,x+80,1120,70,80,hx('4d9a48'),9);c.rectangle(x+70,1180,20,110);F(c,hx('8a5a3a'),7);return
        c.rectangle(x,1130,230,165);F(c,hx('c4503d'),9);poly(c,[(x-20,1136),(x+40,1040),(x+190,1040),(x+250,1136)],hx('5b6472'),9);c.rectangle(x+80,1190,70,104);F(c,WH,8);line(c,[(x+84,1194),(x+146,1290)],K,7);line(c,[(x+146,1194),(x+84,1290)],K,7)
        ell(c,x+300,1215,40,82,hx('d6dce2'),9);c.rectangle(x+260,1210,80,84);F(c,hx('d6dce2'),9)
    rep(sc*.4,430,farm);ground(c,1,sc)
    def sheep(x,i):
        for q in(-24,20):line(c,[(x+q,1290),(x+q,1318)],K,11)
        ell(c,x,1262,50,34,WH,8);ell(c,x+48,1250,20,24,K,0);ell(c,x+54,1246,5,5,WH,0)
    rep(sc*.8+200,640,sheep)
def w2(c,t,sc):
    sky(c,2,t);c.new_path();c.arc(820,520,120,0,2*PI);F(c,hx('fff1a8'),9)
    def mesa(x,i):h=150+(i%3)*50;poly(c,[(x,1295),(x+50,1295-h*.72),(x+70,1290-h),(x+330,1290-h),(x+352,1295-h*.7),(x+430,1295)],hx('c8452a'),9);line(c,[(x+70,1310-h*.8),(x+345,1310-h*.8)],hx('a2331f'),9)
    rep(sc*.14,560,mesa);hills(c,1200,26,620,sc*.28,'e2703a');ground(c,2,sc)
    def tuft(x,i):
        for q in range(-4,5):line(c,[(x,1306),(x+q*15,1250+abs(q)*6)],K,13)
        for q in range(-4,5):line(c,[(x,1306),(x+q*15,1250+abs(q)*6)],hx('d9c25a'),6)
    rep(sc*.8,330,tuft)
    def sign(x,i):
        if i%2:return
        line(c,[(x,1295),(x,1120)],K,16);c.save();c.translate(x,1110);c.rotate(PI/4);c.rectangle(-58,-58,116,116);F(c,YE,9);c.restore();text(c,'NO SEA',x,1106,36,K,BG);text(c,'AHEAD',x,1142,34,K,BG)
    rep(sc*.8+300,900,sign)
def w3(c,t,sc):
    sky(c,3,t);rep(t*30,620,lambda x,i:cloud(c,x,500+(i%2)*110,1.15,hx('ffe3d8')))
    def bad(x,i):
        h=210+(i*53%4)*34;P=[(x-10,1295),(x+40,1295-h*.55),(x+90,1295-h*.6),(x+130,1295-h),(x+170,1295-h*.96),(x+215,1295-h*.5),(x+270,1295-h*.62),(x+330,1295)];poly(c,P,hx('e9b7a0'),0)
        c.save();c.new_path();[c.line_to(*q) for q in P];c.clip()
        for q in range(7):c.rectangle(x-20,1295-h+q*44,380,16);F(c,hx('c9717a'),0)
        c.restore();c.new_path();[c.line_to(*q) for q in P];c.set_source_rgb(*K);c.set_line_width(9);c.stroke()
    rep(sc*.16,300,bad);hills(c,1235,16,520,sc*.35,'efc65a');ground(c,3,sc)
    def bison(x,i):
        if i%2:return
        for q in(-64,-44,40,58):line(c,[(x+q,1250),(x+q,1312)],K,16)
        c.new_path();c.move_to(x-96,1240);c.curve_to(x-90,1180,x-20,1190,x+20,1150);c.curve_to(x+70,1120,x+110,1180,x+92,1240);c.curve_to(x+60,1290,x-80,1280,x-96,1240);c.close_path();F(c,hx('6a4030'),8);ell(c,x+104,1232,38,42,hx('4a2a22'),8);line(c,[(x+96,1196),(x+112,1180)],CR,9);ell(c,x+114,1226,5,5,WH,0)
    rep(sc*.7+60,620,bison)
def w4(c,t,sc):
    sky(c,4,t)
    for i in range(40):
        x,y=(i*271)%W,(i*167)%620+30;a=.5+.5*S_(t*3+i);ell(c,x,y,2+a*2,2+a*2,WH,0)
    def pk(x,i):
        h=290+(i*71%5)*38;poly(c,[(x-150,1295),(x+60,1295-h),(x+280,1295)],hx('7d86c4'),9);poly(c,[(x+60-h*.21,1295-h*.7),(x+60,1295-h),(x+60+h*.22,1295-h*.7),(x+60+h*.1,1295-h*.76),(x+60,1295-h*.66),(x+60-h*.1,1295-h*.77)],WH,7)
    rep(sc*.1,230,pk);hills(c,1180,40,700,sc*.26,'e7c79a');ground(c,4,sc)
    def camel(x,i):
        if i%2:return
        for q in(-58,-38,36,56):line(c,[(x+q,1210),(x+q,1312)],K,15);line(c,[(x+q,1210),(x+q,1308)],hx('b57a45'),6)
        c.new_path();c.move_to(x-80,1220);c.curve_to(x-76,1170,x-50,1176,x-38,1128);c.curve_to(x-20,1100,x-10,1160,x,1172);c.curve_to(x+14,1160,x+22,1100,x+40,1126);c.curve_to(x+54,1170,x+76,1180,x+78,1214);c.curve_to(x+50,1250,x-60,1250,x-80,1220);c.close_path();F(c,hx('b57a45'),8)
        limb(c,[(x+70,1206),(x+112,1196),(x+122,1130)],hx('b57a45'),20);ell(c,x+138,1122,32,18,hx('b57a45'),8);ell(c,x+136,1117,4,4,K,0)
    rep(sc*.6+250,720,camel)
WO=[w0,w1,w2,w3,w4]
# ---------- billboard with a true-distance map
SW,SH=800,600;CX,CY=540,735
CF=dict(uk=('a8e0f5','dfe8c8','6fbf52',240),au=('a8e0f5','f0a35a','f0a35a',215),us=('a8e0f5','dfe3cf','f3c94d',205),cn=('a8e0f5','eecf9c','eecf9c',205))
def cam(k):
    g=G[k];r=CF[k][3];P=[(h,np.array(p)*r/g['R']) for h,p in g['rings']];P=[(0 if k=='us' and p[:,1].min()<-.6*r else h,p) for h,p in P];return P,r # Alaska is outside this map
GEO={k:cam(k) for k in CF}
def board(c,t,a,b):
    """posts, frame. returns context translated to the board center, clipped later"""
    x=(1-ez(t,a,a+.45))*1000-ez(t,b-.32,b)*0;y=0;r=.012*S_(t*5);c.save();c.translate(CX+x,CY);c.rotate(r)
    for q in(-270,270):c.rectangle(q-17,SH/2-10,34,290);F(c,hx('8a5a3a'),9)
    rr(c,-SW/2-20,-SH/2-20,SW+40,SH+40,26);F(c,hx('b9784a'),11)
    for q in(-1,1):
        for w_ in(-1,1):ell(c,q*(SW/2-2+0),w_*(SH/2+0),0.1,0.1,K,0)
def mapsign(c,t,k,a,b,hit,lab):
    P,r=GEO[k];cf=CF[k];board(c,t,a,b);c.save();c.rectangle(-SW/2,-SH/2,SW,SH);F(c,hx(cf[0]),8);c.rectangle(-SW/2,-SH/2,SW,SH);c.clip()
    for h in(0,1):
        c.new_path()
        for q,p in P:
            if q==h or (h==0 and False):
                c.new_sub_path();[c.line_to(*v) for v in p];c.close_path()
        c.set_source_rgb(*hx(cf[1+h]));c.fill_preserve()
        if h:c.set_source_rgb(*K);c.set_line_width(6);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
        else:c.set_source_rgb(*hx(cf[1]));c.set_line_width(1.5);c.stroke()
    u=ez(t,hit-.75,hit);R=r*u
    if R>2:
        c.new_path();c.arc(0,0,R,0,2*PI);c.set_source_rgba(*RD,.26);c.fill_preserve();c.set_source_rgb(*K);c.set_line_width(15);c.stroke_preserve();c.set_source_rgb(*RD);c.set_line_width(7);c.stroke()
        g=G[k]['hit'][-1];line(c,[(0,0),(R*math.cos(g),R*S_(g))],K,15);line(c,[(0,0),(R*math.cos(g),R*S_(g))],WH,7)
    c.restore()
    if t>hit:
        for g in G[k]['hit']:
            z=back(seg(t,hit,hit+.18));x,y=r*math.cos(g),r*S_(g)
            burst(c,x,y,34*z,YE,t)
    if k=='cn' and t>hit+.1:
        for n,x,y in(('ARCTIC OCEAN',-105,-262),('PACIFIC',300,40),('INDIAN OCEAN',-75,278)):text(c,n,x,y,36,WH,BG,stroke=10,sc=K)
    z=back(seg(t,a+.4,a+.6));ell(c,0,0,19*z+.01,19*z+.01,RD,8)
    if t>lab[1]:
        z=back(seg(t,lab[1],lab[1]+.16));c.save();c.translate(0,64);c.scale(z,z);w=width(c,lab[0],46,BG)+44;rr(c,-w/2,-32,w,62,14);F(c,WH,8);text(c,lab[0],0,16,46,K,BG);c.restore()
    c.restore()
def burst(c,x,y,r,col,t,n=9):
    c.new_path()
    for i in range(n*2):
        q=i*PI/n+t*.6;R=r if i%2==0 else r*.52;c.line_to(x+R*math.cos(q),y+R*S_(q))
    c.close_path();F(c,col,7)
def scale_sign(c,t,a):
    """all four distances to one scale, circles sharing the bottom point"""
    board(c,t,-9,99);c.rectangle(-SW/2,-SH/2,SW,SH);F(c,hx('fff1cf'),8);f=262/1560;b=SH/2-26
    for i,(m,col,n,la) in enumerate([(1560,'f0413c','CHINA 1,560',-90),(1025,'ffd23f','USA 1,025',0),(570,'ff9326','AUSTRALIA 570',0),(70,'6fbf52','UK 70',0)]):
        z=back(seg(t,a+.01+i*.15,a+.2+i*.15));R=m*f*z
        if z<=0:continue
        c.new_path();c.arc(-118,b-R,max(1,R),0,2*PI);F(c,hx(col),8)
        y=-218+i*104;c.save();c.translate(282,y);c.scale(z,z);w=width(c,n,42,BG);rr(c,-w/2-20,-32,w+40,60,14);F(c,hx(col),7);text(c,n,0,15,42,K if i in(1,2,3) else WH,BG);c.restore()
    text(c,'MILES, TO SCALE',282,214,34,K,BG);c.restore()
# ---------- headings
def head(c,s,y,z,col,u=1,sh=8):
    if u<=0:return
    q=back(u);m=min(z,z*960/width(c,s,z,BG));c.save();c.translate(540,y);c.scale(q,q);c.rotate(-.025);text(c,s,sh,sh,m,K,BG,stroke=26,sc=K);text(c,s,0,0,m,col,BG,stroke=20,sc=K);text(c,s,0,0,m,col,BG);c.restore()
def count(c,t,name,mi,km,a,hit):
    head(c,name,232,104,WH,seg(t,a+.15,a+.35));u=ez(t,hit-.75,hit);v=mi*u
    if u>0:head(c,f'{int(round(v)):,} MILES',372,168+18*max(0,1-abs(t-hit-.08)/.14),YE)
SC=lambda t:1050*(min(t,L[6]+.1)+ (lambda u:.3*(1-(1-u)**2)*1)(seg(t,L[6]+.1,L[6]+.7)))
N=[L[0],L[2]-.14,L[3]-.14,L[4]-.14,L[5]-.14]
HIT=[wd(2,'seventy')+.1,wd(3,'seventy')+.1,wd(4,'thousand')+.12,wd(5,'fifteen')+.25]
def dust(c,x,y,t):
    for i in range(4):
        u=(t*3+i*.25)%1;ell(c,x-60-190*u,y-10-30*u,26*(1-u)+4,20*(1-u)+4,WH,5)
FOL=dict(SUBSCRIBE='SUBSCRIBED!',FOLLOW='FOLLOWING!')[CTA]
def scene(c,t):
    k=max(i for i in range(5) if t>=N[i]) if t>=N[0] else 0
    sc=SC(t);WO[k](c,t,sc);ph=t*15
    # comic panel wipe
    for j in range(1,5):
        d=t-(N[j]-.0)
        if 0<=d<.26:
            X=lerp(W+500,-420,d/.26);c.save();c.new_path();[c.line_to(*q) for q in((-900,-10),(X+230,-10),(X-230,H+10),(-900,H+10))];c.close_path();c.clip();WO[j-1](c,t,sc);c.restore();line(c,[(X+230,-10),(X-230,H+10)],K,46);line(c,[(X+230,-10),(X-230,H+10)],WH,24)
    Y=1420
    if t<L[2]-.1: # hook
        z=1.5-.28*ez(t,L[1]-.2,L[1]+.3);u=S_(t*7)
        if t<L[1]-.05:head(c,'RUN!',330,300+14*S_(t*16),YE)
        else:head(c,'HOW FAR',262,190,WH,seg(t,L[1]-.05,L[1]+.13));head(c,'FROM THE SEA?',430,170,YE,seg(t,wd(1,'from')-.05,wd(1,'from')+.13))
        dust(c,700,Y,t);cone(c,760+18*u,Y,z*.86,ph,1);lun=max(0,S_(t*5.2))**3
        gull(c,290+lun*110,870+40*S_(t*6)+lun*90,z*1.02,t*17,.16+.1*lun,beak=.5+.5*S_(t*22))
        return
    if t<L[6]-.12:
        i=k-1;nm,mi,km,key,lab=[('BRITAIN',70,113,'uk',('DERBYSHIRE',wd(2,'hello')+.05)),('AUSTRALIA',570,920,'au',('THE OUTBACK',wd(3,'hello')+.05)),('AMERICA',1025,1650,'us',('SOUTH DAKOTA',wd(4,'hello')+.05)),('NORTHWEST CHINA',1560,2510,'cn',('WORLD RECORD',wd(5,'champion')))][i]
        a=N[k]+.05;b=(N+[L[6]])[k+1];sw=wd(5,'miles')+.25
        if i==3 and t>sw:scale_sign(c,t,sw);burst_ok=0
        else:mapsign(c,t,key,a,b,HIT[i],lab)
        if i==3 and t<wd(5,'northwest')-.1:head(c,'WORLD CHAMPION?',300,150,YE,seg(t,a+.1,a+.3))
        else:count(c,t,nm,mi,km,wd(5,'northwest')-.25 if i==3 else a,HIT[i])
        if t>HIT[i]+.12:
            s=f'{km:,} KM';w=width(c,s,50,BG);rr(c,150,1000,w+44,62,14);F(c,WH,7);text(c,s,172+w/2,1049,50,K,BG)
        he=wd(i+2,'hello') if i<3 else 99;hop=abs(S_(seg(t,he,he+.5)*PI))*90
        gap=[300,380,470,560][i]+30*S_(t*3);tire=i*.02
        dust(c,700,Y,t);cone(c,720,Y-hop,.86,ph,1,'panic' if t<he else 'shock',-1)
        gull(c,720-gap,1180+30*S_(t*6+i)-hop*.3,.78-.05*i,t*(17+2*i),.08+tire,beak=.5+.5*S_(t*20))
        return
    # safe? no.
    no=L[7]
    if t<no-.05:
        st=ez(t,L[6],L[6]+.7);head(c,'FINALLY SAFE?',300,170,WH,seg(t,L[6]+.05,L[6]+.25))
        cone(c,620,Y,1.0+.25*st,ph if st<.95 else 0,1-st,'panic' if st<.9 else 'relief',1)
        if st>=.9:
            for i in range(3):u=(t*.8+i*.33)%1;heart(c,760+40*S_(u*6+i),1010-240*u,26*(1-u*.5))
        # hat rising behind the dune as a hint
        r=ez(t,no-.75,no-.1);hide(c,220,1500-90*r,1.25,t)
        return
    ct=25.55
    if t<ct:
        j=back(seg(t,no,no+.22));sh=12*S_(t*70)*(1-seg(t,no,no+.35));c.save();c.translate(sh,0)
        head(c,'NOPE!',340,330,RD,seg(t,no-.02,no+.14)) if t<wd(7,'plenty')-.05 else (head(c,'GULLS LIVE',262,180,WH,seg(t,wd(7,'plenty')-.05,wd(7,'plenty')+.12)),head(c,'INLAND TOO',430,190,YE,seg(t,wd(7,'live')-.05,wd(7,'live')+.12)))
        for i,(x,s) in enumerate([(120,.62),(930,.66),(330,.5),(760,.48)]):
            q=wd(7,'plenty')+.1+i*.16;u=back(seg(t,q,q+.2))
            if u>0:gull(c,x,(1000 if i<2 else 880)+30*S_(t*7+i)+(1-u)*900,s,t*16+i*2,0,beak=.5+.5*S_(t*20+i),sx=1 if x<540 else -1)
        hop=abs(S_(seg(t,no,no+.4)*PI))*150;cone(c,720,Y-hop,1.05,t*30,.25,'shock',-1)
        gull(c,270,Y+20+(1-j)*500,1.35,t*9,0,'stand',beak=.3+.6*abs(S_(t*14)) ,hat=True);c.restore();return
    # like and subscribe: two beach signs, the gull lands on them
    lk,sb=ct+.62,ct+1.42;drop=(1-back(seg(t,ct,ct+.28)))*-900
    head(c,'GULLS LIVE',262,180,WH);head(c,'INLAND TOO',430,190,YE)
    def sgn(x,wd_,lab,on,col,q):
        d=26*S_(seg(t,q,q+.22)*PI);y=980+drop+d
        line(c,[(x,y+70),(x,GYY+30)],K,34);line(c,[(x,y+70),(x,GYY+24)],hx('8a5a3a'),18);rr(c,x-wd_/2,y-66,wd_,132,24);F(c,hx('39b36b') if on else col,11);text(c,lab,x,y+30,84*min(1,(wd_-50)/width(c,lab,84,BG)),WH,BG)
        if on and t<q+.5:
            for i in range(8):g=i*PI/4;r0=80+260*seg(t,q,q+.45);line(c,[(x+r0*1.3*math.cos(g),y+r0*S_(g)),(x+(r0+34)*1.3*math.cos(g),y+(r0+34)*S_(g))],YE,11*(1-seg(t,q,q+.5))+1)
    sgn(240,330,'LIKED!' if t>lk else 'LIKE',t>lk,hx('2f7df0'),lk);sgn(725,520,FOL if t>sb else CTA,t>sb,RD,sb)
    top=980-66
    P=[(ct-.01,270,Y+20,0),(lk,225,top,300),(sb-.28,225,top,0),(sb,700,top,190),(DUR,700,top,0)]
    for (a,x0,y0,_),(b,x1,y1,h) in zip(P,P[1:]):
        if a<=t<=b:u=seg(t,a,b);gx=lerp(x0,x1,ease(u));gy=lerp(y0,y1,ease(u))-h*S_(u*PI);air=h>0 and .05<u<.95;break
    sq=max(S_(seg(t,q,q+.2)*PI) for q in(lk,sb));run=seg(t,ct+.1,ct+.5)
    X=760+ez(t,ct+.15,ct+1.25)*240;cone(c,X,Y+70,.8,t*14,1 if t<ct+1.25 else .1,'shock',-1,lost=t>sb+.35)
    gull(c,gx,gy,.95,t*24,0,'fly' if air else 'stand',beak=.1 if not air else .6,hat=True,squash=sq,fry=t>sb+.35)
def heart(c,x,y,r):c.new_path();c.move_to(x,y+r);c.curve_to(x-r*1.8,y-r*.2,x-r*.8,y-r*1.3,x,y-r*.4);c.curve_to(x+r*.8,y-r*1.3,x+r*1.8,y-r*.2,x,y+r);c.close_path();F(c,hx('ff6b8a'),6)
def hide(c,x,y,s,t):
    c.save();c.rectangle(0,0,W,1400);c.clip();gull(c,x,y+170,s,0,0,'stand',hat=True);c.restore()
    c.new_path();c.move_to(-20,1500);c.curve_to(60,1360,330,1350,470,1500);c.close_path();F(c,hx('c9a272'),9)
    c.rectangle(-20,1492,500,30);c.set_source_rgb(*hx('d8b78c'));c.fill()
def caps(c,t):
    cur=None
    for r in T:
        for q,s in r['cap']:
            if q-.02<=t<=r['e']+.12:cur=(q,s)
    if not cur:return
    q,s=cur;s=s.upper();z=min(88,88*900/width(c,s,88,BG));w=width(c,s,z,BG);u=.88+.12*back((t-q)/.12);y=1545
    c.save();c.translate(540,y);c.scale(u,u);c.rotate(.012);rr(c,-w/2-34,-62,w+68,124,30);c.set_source_rgba(*K,1);c.fill();rr(c,-w/2-26,-54,w+52,108,24);c.set_source_rgb(*WH);c.fill();text(c,s,0,31,z,K,BG);c.restore()
def frame(t):
    s,c=surf();c.save()
    for q in HIT+[L[7]]:
        d=t-q
        if 0<=d<.25:c.translate(540,960);c.scale(1+.03*(1-d/.25),1+.03*(1-d/.25));c.translate(-540+9*S_(d*80)*(1-d/.25),-960)
    scene(c,t);c.restore();caps(c,t);return out(s)
if __name__=='__main__':
    import shutil
    main(frame,DUR,'gull'+('' if CTA=='SUBSCRIBE' else '_fb'),lambda p:shutil.copy('gull_fx.wav',p))
