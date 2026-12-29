"""Original music and synthesized sound effects for the Whittier Short -> whittier_music.wav"""
import json,numpy as np,soundfile as sf
T=json.load(open('whittier.json'));L=[r['t'] for r in T];E=[r['e'] for r in T];cw=lambda i,s:next(q for q,x in T[i]['cap'] if s in x)
sr=44100;D=39.83;n=int(sr*D);m=np.zeros(n);fx=np.zeros(n);R=np.random.default_rng(4)
def add(o,t,x,g=1):
    k=max(0,int(t*sr));x=x[:max(0,n-k)];o[k:k+len(x)]+=g*x
ts=lambda d:np.arange(int(sr*d))/sr
def lp(x,w):return np.convolve(x,np.ones(w)/w,'same')
b=60/104;CH=[(146.83,185,220,277.18),(196,246.94,293.66,369.99),(123.47,146.83,185,220),(196,220,246.94,329.63)] # Dmaj7 Gmaj7 Bm7 G6/9
ARP=[0,2,3,1,2,3,1,2];night=lambda t:L[3]<t<E[3] or t>L[10]-.3
k=0
while k*b/2<D:
    t=k*b/2;c=CH[(k//8)%4];x=ts(1.2);f=c[ARP[k%8]]*(4 if k%4==3 else 2)
    add(m,t,np.exp(-x*5.5)*(np.sin(2*np.pi*f*x)+.45*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*14)+.2*np.sin(2*np.pi*f*5.4*x)*np.exp(-x*30)),.13)
    if k%8==0:
        x=ts(4*b*1.1);e=np.sin(np.pi*np.minimum(1,x/x[-1]))**.6
        for f in c:add(m,t,e*(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.005*x)),.045)
        x=ts(1.4);add(m,t,np.exp(-x*2.2)*np.sin(2*np.pi*c[0]/2*x),.26)
    if k%8==5:x=ts(.7);add(m,t,np.exp(-x*4)*np.sin(2*np.pi*c[0]/2*x),.18)
    if not night(t):
        if k%4==0:x=ts(.35);add(m,t,np.sin(2*np.pi*(48*x+7*(1-np.exp(-x*32))))*np.exp(-x*11),.33)
        if k%4==2:x=R.standard_normal(int(sr*.12));add(m,t,np.diff(x,prepend=0)*np.exp(-np.arange(len(x))/900),.045)
        x=R.standard_normal(1500);add(m,t,np.diff(x,prepend=0)*np.exp(-np.arange(1500)/350),.03) # sleigh-like shaker
    k+=1
def whoosh(t,d=.8,g=.3):
    x=ts(d);u=x/d;z=R.standard_normal(len(x));a=lp(z,60);c=lp(z,9);add(fx,t,np.sin(np.pi*u)**2*(a*3*(1-u)+c*u),g)
def pop(t,f=520):x=ts(.16);add(fx,t,np.sin(2*np.pi*(f*x+f*.5*x*x*4))*np.exp(-x*26),.3)
def thunk(t,g=.6):x=ts(.5);add(fx,t,np.sin(2*np.pi*(55*x+6*(1-np.exp(-x*40))))*np.exp(-x*9)+.3*lp(R.standard_normal(len(x)),12)*np.exp(-x*30),g)
whoosh(2.5,1.3,.35);whoosh(4.5,1.0,.3)
x=ts(1.1);env=np.minimum(1,x*14)*np.minimum(1,(1.1-x)*5);add(fx,cw(2,'Shared')-.35,env*sum(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x) for f in(311,370,415,494)),.05) # horn
x=ts(1.9);add(fx,cw(2,'One lane')+.1,lp(R.standard_normal(len(x)),180)*np.sin(np.pi*x/1.9),1.6)
thunk(cw(3,'the gates')+.55,.8);whoosh(E[3]-.05,.5,.3)
x=ts(1.5);add(fx,E[3]+.1,lp(R.standard_normal(len(x)),120)*np.sin(np.pi*x/1.5),1.6)
pop(cw(4,'Whittier'));pop(cw(4,'Popul'),640)
for i in range(14):pop(cw(5,'14 floors')-.8+.8*i/14,420+i*35)
for i,s in enumerate(['post','grocery','laundromat','church']):whoosh(cw(6,s)-.15,.4,.25);pop(cw(6,s)+.02,480+i*70)
whoosh(L[7]+.2,1.0,.3);pop(L[7]+1.05,600)
x=ts(E[8]-L[8]+.9);w=lp(R.standard_normal(len(x)),45);add(fx,L[8]-.3,w*np.sin(np.pi*x/x[-1])**.7*(.7+.3*np.sin(x*2.6)),.75)
for s in('mail','buy'):pop(cw(9,s),700)
pop(cw(9,'class')-.2,760);pop(cw(9,'without'),380)
whoosh(L[10]-.4,.9,.3);thunk(L[10]+.75,.9)
m=m/np.abs(m).max()*.5;o=m+.55*np.clip(fx,-1,1);o*=np.minimum(1,(D-np.arange(n)/sr)/.5);sf.write('whittier_music.wav',o/np.abs(o).max()*.75,sr)
