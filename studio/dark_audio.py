"""Original night-drive music and synthesized sounds for dark.py. args: out.wav duration"""
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,lfilter,fftconvolve
import dark
T,L,E,wd=dark.T,dark.L,dark.E,dark.wd;sr=44100;D=float(sys.argv[2]);n=int(sr*D);R=np.random.default_rng(8);mu=np.zeros(n);pad=np.zeros(n);fx=np.zeros(n)
ts=lambda d:np.arange(int(sr*d))/sr;F=lambda s:440*2**((s-69)/12)
def add(o,t,x,g=1):
    k=max(0,int(t*sr));x=x[:max(0,n-k)];o[k:k+len(x)]+=g*x
def lp(x,f):b,a=butter(2,f/(sr/2));return lfilter(b,a,x)
b=60/112;bar=4*b;PR=[(38,(62,65,69,72)),(34,(62,65,69,70)),(41,(60,65,69,72)),(36,(60,64,67,74))];sky=19.2
k=0
while k*bar<D:
    ba,ch=PR[k%4];t0=k*bar;x=ts(bar+.5);env=np.minimum(1,x/.25)*np.minimum(1,(bar+.5-x)/.5);hi=t0>=sky-.6
    for c in ch:
        w=sum(((x*F(c)*q)%1)*2-1 for q in(1,1.006,.994));add(pad,t0,lp(w,1700 if hi else 900)*env,.035 if hi else .028)
    for j in range(8):
        t=t0+j*b/2
        if t<sky-.1 or t>sky+1.9:
            x=ts(.26);add(mu,t,lp(((x*F(ba)*1)%1)*2-1,520)*np.exp(-x*9)+np.sin(2*np.pi*F(ba)*x)*np.exp(-x*7)*.8,.42)
            if j%2==0 and not 7.5<t<9.7:x=ts(.25);add(mu,t,np.sin(2*np.pi*(46*x+9*(1-np.exp(-x*34))))*np.exp(-x*13),.8)
            if j%4==2 and not 7.5<t<9.7:x=ts(.2);add(mu,t,lfilter([1,-1],[1],R.standard_normal(len(x)))*np.exp(-x*24),.16)
            x=ts(.05);add(mu,t+b/4,np.diff(R.standard_normal(len(x)+1))*np.exp(-x*95),.07)
    for j in range(16):
        t=t0+j*b/4;f=F(ch[[0,2,1,3,2,0,3,1][(j+k)%8]]+12);x=ts(.5)
        if t<D-.3:add(mu,t,(np.sin(2*np.pi*f*x+.9*np.sin(2*np.pi*f*2*x)*np.exp(-x*14)))*np.exp(-x*(5 if hi else 11)),.10 if hi else .075)
    k+=1
def whoosh(t,d=.5,g=.3,f=(500,4000)):x=ts(d);b_,a_=butter(2,[f[0]/22050,f[1]/22050],'band');add(fx,t,lfilter(b_,a_,R.standard_normal(len(x)))*np.sin(np.pi*x/d)**2,g*2)
def thud(t,g=.7):x=ts(.5);add(fx,t,np.sin(2*np.pi*(44*x+12*(1-np.exp(-x*22))))*np.exp(-x*8),g)
def bell(t,s,g=.2,d=1.2):x=ts(d);f=F(s);add(fx,t,(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*6))*np.exp(-x*4),g)
def buzz(t,g=.25):x=ts(.28);add(fx,t,np.sign(np.sin(2*np.pi*130*x))*np.exp(-x*7),g*.6)
whoosh(-.05,.9,.3);thud(0,.6);whoosh(1.2,1.5,.2,(200,1500))
x=ts(1.5);add(fx,L[1],np.sin(2*np.pi*(220*x+150*x*x))*np.sin(np.pi*x/1.5),.07);bell(wd(1,'three'),81,.2)
thud(L[2]+.1,.7)
for i in range(70):q=R.random();bell(L[2]+1.05+q*1.1,[74,77,81,84,86][i%5]+(12 if i%3 else 0),.03,.25)
bell(wd(2,'union'),86,.16)
for g,s in((wd(3,'ten')-.08,.5),(wd(3,'one')-.08,.5)):thud(g,s)
buzz(wd(3,'ten')+.47);buzz(L[4]-.02)
a=wd(4,'two')-.05
for i in range(16):bell(a+i*.037,98-i,.05,.12)
thud(a+.6,.6);bell(a+.62,74,.25);bell(a+.62,81,.18)
for i in(0,.14):thud(L[5]+.28+i,.8)
# crowd: filtered noise swell with moving vowel tone
x=ts(2.3);cr=lfilter(*butter(2,[350/22050,1500/22050],'band'),R.standard_normal(len(x)));cr*=(np.minimum(1,x/1.1)**2)*np.minimum(1,(2.3-x)/.5)*(1+.25*np.sin(2*np.pi*5*x+np.sin(2*np.pi*1.3*x)));add(fx,L[5]+.55,cr,.55)
x=ts(2.7);rn=lfilter(*butter(2,[1800/22050,9000/22050],'band'),R.standard_normal(len(x)))*np.minimum(1,x/.3)*(1-x/2.7)**1.3;add(fx,L[6]-.05,rn,.35)
x=ts(1.5);r_=lfilter(*butter(2,[300/22050,5000/22050],'band'),R.standard_normal(len(x)))*(x/1.5)**2.5*np.minimum(1,(1.5-x)*25);add(fx,17.7,r_,.55);thud(sky,.6)
for i,s in enumerate((74,77,81,86,89)):bell(sky+.15+i*.13,s,.16,2)
x=ts(7);cz=lfilter(*butter(2,[3800/22050,4600/22050],'band'),R.standard_normal(len(x)))*(np.sin(2*np.pi*11*x)>.1)*(.5+.5*np.sin(2*np.pi*.7*x))*np.minimum(1,x)*np.minimum(1,(7-x));add(fx,sky+.3,cz,.05)
whoosh(21.35,.5,.14,(3000,9000))
ca=L[9]-.12;whoosh(ca-.05,.6,.35);x=ts(2.6);cy=sum(np.sign(np.sin(2*np.pi*f*x)) for f in(220,277));add(fx,ca+.3,lp(cy,700)*np.minimum(1,x*3)*np.minimum(1,(2.6-x)*6),.03)
whoosh(E[9],.45,.25,(200,1500))
q=E[9]+.30
for i in range(16):bell(q+i*.045,[74,76,77,81,84,86,89,93][i%8],.07,.6)
bell(q+.85,86,.25);[bell(q+.6+i*.055,[69,72,74,77][i%4]+12,.05,.4) for i in range(12)];thud(q+1.6,.4);bell(q+1.62,93,.22);bell(q+1.62,86,.2)
ir=R.standard_normal(int(sr*1.6))*np.exp(-ts(1.6)*3.6);ir/=np.sqrt((ir**2).sum())
m=mu/np.abs(mu).max()*.6+pad/np.abs(pad).max()*.34;m=m+.22*fftconvolve(m,ir)[:n];f=fx+.3*fftconvolve(fx,ir)[:n]
o=m/np.abs(m).max()*.72+.6*np.tanh(f);o*=np.minimum(1,(D-np.arange(n)/sr)/.4);sf.write(sys.argv[1],o/np.abs(o).max()*.82,sr)
