"""Original surf-rock music and synthesized cartoon sounds for gull.py. args: out.wav duration"""
import sys,numpy as np,soundfile as sf
import gull
from scipy.signal import butter,lfilter,fftconvolve
T,L,wd,HIT,N=gull.T,gull.L,gull.wd,gull.HIT,gull.N;sr=44100;D=float(sys.argv[2]);n=int(sr*D);R=np.random.default_rng(7);gt=np.zeros(n);m=np.zeros(n);fx=np.zeros(n)
ts=lambda d:np.arange(int(sr*d))/sr;F=lambda s:440*2**((s-69)/12)
def add(o,t,x,g=1):
    k=max(0,int(t*sr));x=x[:max(0,n-k)];o[k:k+len(x)]+=g*x
def pluck(f,d,bright=.5,dec=.996):
    p=int(sr/f);b=R.uniform(-1,1,p);b=lfilter([bright],[1,bright-1],b);x=np.zeros(int(sr*d));x[:p]=b[:len(x)]
    a=np.zeros(p+2);a[0]=1;a[p]=-dec*.5;a[p+1]=-dec*.5;return lfilter([1],a,x)*np.minimum(1,(d-ts(d))*80)
b=60/164;bar=4*b;stop=L[6]-.05;go=L[7]
PR=[(40,[64,67,71]),(40,[64,67,71]),(43,[62,67,71]),(45,[64,69,72]),(40,[64,67,71]),(48,[64,67,72]),(47,[63,66,71]),(40,[64,67,71])]
ME=[76,76,79,78,76,74,71,None,74,74,76,74,71,69,67,None,79,79,83,81,79,78,74,None,76,78,79,81,83,81,78,75]
def band(t0,t1,off=0):
    k=0
    while t0+k*b/2<t1-.05:
        t=t0+k*b/2;ba,ch=PR[((k//8)+off)%8]
        add(m,t,pluck(F(ba-12+(7 if k%8 in(4,6) else 0)),b*.5,.25,.99),.9)
        z=ME[(k+off*4)%32]
        if z:
            for q in range(3):add(gt,t+q*b/6,pluck(F(z-12),b/5.2,.75,.99),.55 if q else .8)
        if k%4==2:
            for s in ch:add(gt,t,pluck(F(s),.16,.6,.98),.28)
            x=ts(.16);add(m,t,(R.standard_normal(len(x))*.6+np.sin(2*np.pi*190*x))*np.exp(-x*26),.45)
        if k%8==5:x=ts(.1);add(m,t,R.standard_normal(len(x))*np.exp(-x*40),.28)
        if k%4==0 or k%8==3:x=ts(.2);add(m,t,np.sin(2*np.pi*(48*x+10*(1-np.exp(-x*35))))*np.exp(-x*15),1)
        x=ts(.05);add(m,t,np.diff(R.standard_normal(len(x)+1))*np.exp(-x*90),.14);k+=1
band(.1,stop);band(go+.38,D-.5,4)
add(gt,D-.5,sum(pluck(F(s),.48,.7) for s in(52,59,64,67,71)),.5)
for i,s in enumerate((64,71,68)):add(gt,L[6]+.1+i*.3,pluck(F(s),1.2,.35),.6) # calm moment
ir=R.standard_normal(int(sr*.9))*np.exp(-ts(.9)*6);ir/=np.sqrt((ir**2).sum());tr=1-.25*(1+np.sin(2*np.pi*7*np.arange(n)/sr))/2
gt=(gt+.35*fftconvolve(gt,ir)[:n])*tr
def squawk(t,g=.3,p=1,d=.26):
    x=ts(d);f=p*(900+650*np.sin(np.pi*np.minimum(1,x/d*1.3)));ph=np.cumsum(f)/sr*2*np.pi;y=np.sign(np.sin(ph))*.4+np.sin(2*ph)*.5+np.sin(3*ph)*.3;y*=1+.5*np.sin(2*np.pi*62*x);add(fx,t,y*np.sin(np.pi*x/d)**.5,g*.5)
def bonk(t,g=.5):x=ts(.3);add(fx,t,np.sin(2*np.pi*(260*x-180*x*x))*np.exp(-x*16)+.5*np.sin(2*np.pi*820*x)*np.exp(-x*40),g)
def whoosh(t,g=.3,d=.32):x=ts(d);b_,a_=butter(2,[700/22050,5000/22050],'band');add(fx,t,lfilter(b_,a_,R.standard_normal(len(x)))*np.sin(np.pi*x/d)**2,g*2)
def slide(t,d,f0,f1,g=.16):x=ts(d);f=f0*(f1/f0)**(x/d);add(fx,t,np.sin(2*np.pi*np.cumsum(f)/sr+1.2*np.sin(2*np.pi*6*x))*np.sin(np.pi*x/d)**.4,g)
def ding(t,f=1320,g=.25):x=ts(.5);add(fx,t,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*9),g)
def boing(t,g=.4):x=ts(.45);add(fx,t,np.sin(2*np.pi*(180*x+14*np.sin(2*np.pi*13*x)*np.exp(-x*5)+160*x*x))*np.exp(-x*6),g)
squawk(.0,.45);squawk(.3,.3,1.15);squawk(1.45,.25,.9)
for a in N[1:]:whoosh(a-.06,.5)
for h in HIT:slide(h-.75,.72,300,1100);bonk(h,.6);ding(h+.05)
for i in(2,3,4):boing(wd(i,'hello')+.02,.22)
for i in range(4):bonk(wd(5,'miles')+.42+i*.16,.25)
slide(L[6],.55,700,260,.14);x=ts(.12)
whoosh(L[7]-.1,.5);squawk(L[7]-.02,.5,.8,.36);bonk(L[7],.6)
for i in range(4):squawk(wd(7,'plenty')+.12+i*.16,.2,1+.12*i,.2)
ct=25.55;whoosh(ct-.1,.35)
for q in(ct+.62,ct+1.42):bonk(q,.5);ding(q+.03,1568 if q>ct+1 else 1175,.35)
squawk(ct+2.1,.35)
mu=gt/np.abs(gt).max()*.5+m/np.abs(m).max()*.55;o=mu/np.abs(mu).max()*.75+.62*np.clip(fx,-1,1);o*=np.minimum(1,(D-np.arange(n)/sr)/.15);sf.write(sys.argv[1],o/np.abs(o).max()*.8,sr)
