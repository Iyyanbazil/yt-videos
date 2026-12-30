"""Original waltz-time 'harbor machine' music and synthesized effects for the water staircase Short. args: out.wav duration"""
import sys,json,numpy as np,soundfile as sf
T=json.load(open('stairs.json'));L=[r['t'] for r in T];E=[r['e'] for r in T];wd=lambda i,s:next(q for q,x in T[i]['w'] if x.startswith(s))
sr=44100;D=float(sys.argv[2]);n=int(sr*D);m=np.zeros(n);fx=np.zeros(n);R=np.random.default_rng(6)
def add(o,t,x,g=1):
    k=max(0,int(t*sr));x=x[:max(0,n-k)];o[k:k+len(x)]+=g*x
ts=lambda d:np.arange(int(sr*d))/sr
lp=lambda x,w:np.convolve(x,np.ones(w)/w,'same')
noise=lambda x:R.standard_normal(len(x))
b=60/168;CH=[(110,164.8,220,261.6),(98,146.8,196,246.9),(87.3,130.8,174.6,220),(82.4,123.5,164.8,207.7)] # Am G F E
UP=[0,2,3,1,2,3];k=0
while k*b<D:
    t=k*b;bar=k//3;c=CH[(bar//2)%4];w=t>L[10]-.1;lift=1+.5*min(1,t/L[10])
    if k%3==0:
        x=ts(.6);add(m,t,np.exp(-x*5)*(np.sin(2*np.pi*c[0]*x)+.35*np.sin(4*np.pi*c[0]*x)),.30)
        if not w:x=ts(.3);add(m,t,np.sin(2*np.pi*(46*x+8*(1-np.exp(-x*35))))*np.exp(-x*12),.30)
        if bar%2==0: # squeezebox-like pad
            x=ts(6*b*1.05);e=np.minimum(1,x*6)*np.minimum(1,(x[-1]-x)*5)
            for f in c[1:]:add(m,t,e*sum(np.sin(2*np.pi*f*h*x*(1+.0012*h))/h for h in(1,2,3,5)),.022 if not w else .030)
    elif not w:x=ts(.09);add(m,t,np.diff(noise(x),prepend=0)*np.exp(-x*60),.05*lift)
    for q in((0,.5) if not w else (0,)): # plucked rising figure, like steps
        f=c[UP[(2*(k%3)+int(q*2))%6]]*(2 if not w else 4);x=ts(.5);add(m,t+q*b,np.exp(-x*9)*(np.sin(2*np.pi*f*x)+.5*np.sin(4*np.pi*f*x)*np.exp(-x*15)+.25*np.sin(6*np.pi*f*x)*np.exp(-x*25)),.095)
    k+=1
def whoosh(t,d=.4,g=.28):x=ts(d);u=x/d;z=noise(x);add(fx,t,np.sin(np.pi*u)**2*(lp(z,50)*3*(1-u)+lp(z,8)*u),g)
def clank(t,g=.35,f=330):x=ts(.5);add(fx,t,np.exp(-x*13)*(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*2.76*x)+.4*np.sin(2*np.pi*f*5.4*x)*np.exp(-x*20))+.8*lp(noise(x),20)*np.exp(-x*45),g)
def pop(t,f=520,g=.26):x=ts(.16);add(fx,t,np.sin(2*np.pi*(f*x+f*2*x*x))*np.exp(-x*26),g)
def thunk(t,g=.8):x=ts(.5);add(fx,t,np.sin(2*np.pi*(55*x+6*(1-np.exp(-x*40))))*np.exp(-x*9)+.4*lp(noise(x),12)*np.exp(-x*30),g)
def pour(t,d,g=.5,w=14):x=ts(d);z=noise(x);add(fx,t,(lp(z,w)*(1+.4*np.sin(x*31))+.15*np.diff(z,prepend=0))*np.minimum(1,x*6)*np.minimum(1,(d-x)*5),g)
def horn(t,g=.10,d=.9):x=ts(d);e=np.minimum(1,x*12)*np.minimum(1,(d-x)*5);add(fx,t,e*sum(np.sin(2*np.pi*98*h*x)/h for h in(1,2,3,4,5)),g)
for a in L[1:]:whoosh(a-.32)
pour(.05,3.6,.28,22);x=ts(3.4);add(fx,.1,np.sin(2*np.pi*(160*x+45*x*x))*np.minimum(1,x*3)*np.minimum(1,(3.4-x)*4),.05);pop(3.45,700)
horn(L[1]+.1);pop(wd(1,'dul'),560);pop(wd(1,'dul')+.25,760)
for i in range(5):thunk(L[2]+.25+i*.2,.35)
whoosh(wd(2,'six')-.1,.7);pop(wd(2,'six')+.5,640)
for i in range(5):clank(wd(3,'takes')+i*.09,.16,240+i*40);pop(wd(3,'called')+i*.07,420+i*70,.2)
clank(L[4]+.75,.5,190);thunk(L[4]+.75);pour(wd(4,'water')-.1,wd(4,'floats')-wd(4,'water')+.4,.6);clank(wd(4,'floats')+.35,.3,220)
u=wd(5,'lake')-L[5]-.05
for i in range(7):clank(L[5]+.05+u*(i+.6)/7,.2,262*2**([0,2,4,5,7,9,11][i]/12));
pop(wd(5,'lake'),700);thunk(wd(6,'wall'),1);pour(L[6]-.1,E[6]-L[6]+.4,.42,9)
for i in range(8):pop(wd(7,'eight')-.25+i*.09,400+i*50,.2)
pop(wd(7,'three'),760);pour(L[8]+.2,1.1,.4);clank(wd(8,'michigan')+.35,.4,210);horn(wd(8,'lake')-.1,.09,.8)
for i in range(16):pop(L[9]+i*.053,330+i*32,.16)
clank(wd(9,'pump'),.45,170);clank(wd(9,'pump')+.18,.45,150);pour(wd(9,'gravity')-.1,1.5,.5)
x=ts(D-L[10]);add(fx,L[10],lp(noise(x),70)*(.7+.3*np.sin(x*2.3))*np.minimum(1,x*2),.7);thunk(wd(10,'closes')+.08,1.2);clank(wd(10,'closes')+.08,.5,140)
for i in range(3):pop(wd(10,'until')-.2+i*.22,620+i*120,.2)
m=m/np.abs(m).max()*.5;o=m+.5*np.clip(fx,-1,1);o*=np.minimum(1,(D-np.arange(n)/sr)/.5);sf.write(sys.argv[1],o/np.abs(o).max()*.75,sr)
