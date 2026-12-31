"""Original chiptune music and synthesized game sounds for states1.py. args: out.wav duration"""
import sys,json,numpy as np,soundfile as sf
T=json.load(open('states1.json'));L=[r['t'] for r in T];E=[r['e'] for r in T];wd=lambda i,s:next(q for q,x in T[i]['w'] if x.startswith(s))
sr=44100;D=float(sys.argv[2]);n=int(sr*D);m=np.zeros(n);fx=np.zeros(n);G=np.random.default_rng(3)
def add(o,t,x,g=1):
    k=max(0,int(t*sr));x=x[:max(0,n-k)];o[k:k+len(x)]+=g*x
ts=lambda d:np.arange(int(sr*d))/sr
def sq(f,d,duty=.5,dec=6,f1=None):
    x=ts(d);fr=f if f1 is None else f*(f1/f)**(x/d);p=np.cumsum(np.broadcast_to(fr,x.shape))/sr%1;y=np.where(p<duty,1.,-1.);y=np.convolve(y,np.ones(5)/5,'same');return y*np.exp(-x*dec)*np.minimum(1,(d-x)*200)
def tri(f,d):x=ts(d);return (2*np.abs(2*((f*x)%1)-1)-1)*np.minimum(1,(d-x)*100)
def nz(d,dec,k=1):x=ts(d);z=np.repeat(G.uniform(-1,1,len(x)//k+1),k)[:len(x)];return z*np.exp(-x*dec)
N=lambda s:440*2**((s-69)/12)
b=60/152;PR=[(48,[60,64,67,72]),(45,[57,60,64,69]),(53,[57,60,65,69]),(55,[59,62,67,71])]
MEL=[7,None,4,7,12,None,11,7,9,None,7,4,2,4,None,None,5,None,9,12,14,None,12,9,11,None,14,11,7,None,9,11]
k=0
while k*b/2<D-.25:
    t=k*b/2;bs,ch=PR[(k//8)%4];cave=L[4]<=t<L[5];sh=-12 if cave else 0
    if k%2==0 or k%8==7:add(m,t,tri(N(bs-12*(k%4==2)*0),b*.45),.30)
    for q in range(2):add(m,t+q*b/4,sq(N(ch[(k*2+q)%4]+12+sh),b/4,.25,16),.055)
    z=MEL[k%32]
    if z is not None and t>L[1]-.1 and not cave:add(m,t,sq(N(60+z+12),b*.55,.5,7),.06)
    if k%4==0:x=ts(.16);add(m,t,np.sin(2*np.pi*(50*x+9*(1-np.exp(-x*40))))*np.exp(-x*18),.5)
    if k%4==2:add(m,t,nz(.12,30,2),.16)
    add(m,t,nz(.03,120),.05);k+=1
coin=lambda t,g=.3:(add(fx,t,sq(988,.07,.5,2),g),add(fx,t+.07,sq(1319,.3,.5,9),g))
def power(t,g=.24):
    for i,s in enumerate((60,64,67,72,76,79)):add(fx,t+i*.045,sq(N(s+12),.09,.5,8),g)
blip=lambda t,f=700,g=.16:add(fx,t,sq(f,.05,.25,30),g)
buzz=lambda t:(add(fx,t,sq(150,.12,.5,3),.32),add(fx,t+.14,sq(110,.26,.5,5),.32))
boom=lambda t,g=.5:add(fx,t,nz(.5,9,8),g)
wipe=lambda t:add(fx,t,nz(.18,12,3)*np.linspace(.3,1,int(sr*.18)),.22)
for i in range(22):blip(.13+i*.062,420+i*38,.11)
for a in L[1:]:wipe(a-.14)
buzz(wd(1,'peaches')+.22);power(wd(1,'peanut'))
for i in range(16):blip(wd(1,'peanut')+.3+i*.075,300+(i*53)%240,.10)
coin(wd(1,'half')+.45)
x=ts(E[2]-L[2]);add(fx,L[2],np.where((62*x+3*np.sin(x*9))%1<.5,1.,-1.)*np.minimum(1,(x[-1]-x)*8),.05)
buzz(wd(2,'kansas')+.05);power(wd(2,"it's"))
for i in range(12):x=ts(.06);add(fx,L[3]+.1+i*.1,sq(230+30*(i%2),.09,.5,4),.06)
power(wd(3,'chilly'));coin(wd(3,'chilly')+.5)
add(fx,L[4]+.25,sq(620,.7,.5,1,150),.12)
for i in range(18):blip(L[4]+.4+i*.12,140+30*(i%2),.12)
power(wd(4,'longest'))
g=wd(5,'geyser');x=ts(3.4);add(fx,g-.12,nz(3.4,.5)*np.minimum(1,(3.4-x)*2),.13)
for d in(0,.35,.6,.9,1.15,1.4,1.6):boom(g-.12+d,.6 if d==0 else .22);add(fx,g-.12+d,sq(200,.25,.5,4,900),.10)
coin(wd(5,'over')+.3);power(wd(6,'high'));add(fx,wd(6,'lowest')-.35,sq(900,.6,.25,1,180),.13)
for i in range(18):blip(wd(6,'lowest')+.55+i*.055,330*2**(i/12),.13)
power(wd(6,'eighteen'),.3);boom(wd(6,'eighteen'),.3)
for i in range(6):blip(L[7]+i*.3,880 if i<5 else 1320,.2)
blip(L[7]+1.10,520,.3);coin(L[7]+1.14,.26);blip(L[7]+1.90,520,.3);power(L[7]+1.94,.28)
m=m/np.abs(m).max()*.5;o=m+.6*np.clip(fx,-1,1);o*=np.minimum(1,(D-np.arange(n)/sr)/.4);sf.write(sys.argv[1],o/np.abs(o).max()*.72,sr)
