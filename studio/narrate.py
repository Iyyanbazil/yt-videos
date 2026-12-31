"""narrate.py script.txt out.wav out.json [speed] : one spoken line per row, optional '|pause' suffix. Writes audio and measured timings."""
import sys,json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');sr=24000
L=[l.rstrip('\n') for l in open(sys.argv[1]) if l.strip()];o=[np.zeros(int(.12*sr))];T=[];pos=.12
for l in L:
    say,cap,pause=(l.split('|')+['',''])[:3];cap=cap or say;pause=float(pause or .22)
    a,_=k.create(say,voice='am_michael',speed=float(sys.argv[4]) if len(sys.argv)>4 else 1.05,lang='en-us');i=np.where(np.abs(a)>.01)[0];a=a[max(0,i[0]-100):i[-1]+900]
    d=len(a)/sr;env=np.convolve(np.abs(a),np.ones(480)/480,'same')
    w=cap.split();g=[];cur=[]
    for x in w:
        cur.append(x)
        if len(cur)==3 or x[-1] in '.?!,:':g.append(' '.join(cur));cur=[]
    if cur:g.append(' '.join(cur))
    wt=np.array([len(x)+2+(3 if x[-1] in '.?!,:' else 0) for x in g],float);wt[-1]-=2;b=np.cumsum(wt)/wt.sum()*d
    c=[0]
    for t in b[:-1]: # snap to the quietest spot near the estimate
        lo,hi=int(max(c[-1]+.15,t-.28)*sr),int(min(d-.1,t+.28)*sr);c.append((lo+int(np.argmin(env[lo:hi])))/sr if hi>lo else t)
    T.append(dict(t=round(pos,3),e=round(pos+d,3),text=cap,cap=[[round(pos+q,3),x] for q,x in zip(c,g)]))
    o+=[a,np.zeros(int(pause*sr))];pos+=d+int(pause*sr)/sr
    print(T[-1]['t'],T[-1]['e'],cap)
o=np.concatenate(o);sf.write(sys.argv[2],o/np.abs(o).max()*.9,sr);json.dump(T,open(sys.argv[3],'w'),indent=0)
