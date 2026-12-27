"""Shared drawing, caption, music and render helpers for Animio Shorts."""
import math,json,sys,subprocess,wave
import numpy as np,cv2,cairocffi as C
from multiprocessing import Pool,cpu_count
W,H,FPS=1080,1920,30
def ease(t):t=min(1,max(0,t));return t*t*t*(t*(6*t-15)+10)
def back(t):
    t=min(1,max(0,t));return 1+2.4*(t-1)**3+1.4*(t-1)**2
def lerp(a,b,u):return a+(b-a)*u
def font(c,z,f='Anton'):c.select_font_face(f);c.set_font_size(z)
def width(c,s,z,f='Anton'):font(c,z,f);return c.text_extents(s)[4]
def text(c,s,x,y,z,col,f='Anton',al=.5,stroke=0,sc=(0,0,0),a=1):
    font(c,z,f);w=c.text_extents(s)[4];c.move_to(x-w*al,y);c.text_path(s)
    if stroke:c.set_source_rgba(*sc,a);c.set_line_width(stroke);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgba(*col,a);c.fill();return w
def pop(c,s,x,y,z,col,u,**k):
    if u<=0:return
    q=back(u);c.save();c.translate(x,y);c.scale(q,q);text(c,s,0,0,z,col,**k);c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def surf(img=None):
    """RGB uint8 array -> cairo surface + context"""
    s=C.ImageSurface(C.FORMAT_RGB24,W,H)
    if img is not None:
        s.flush();b=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);b[...,0]=img[...,2];b[...,1]=img[...,1];b[...,2]=img[...,0];s.mark_dirty()
    return s,C.Context(s)
def out(s):s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def captions(c,T,t,y,z,col,f,stroke,sc,hot=None):
    cur=None
    for r in T:
        for k,(q,s) in enumerate(r['cap']):
            if q<=t<=r['e']+.25:cur=(q,s)
    if not cur:return
    q,s=cur;m=min(z,z*980/width(c,s,z,f));u=back((t-q)/.12+.55)
    c.save();c.translate(540,y);c.scale(u,u);text(c,s,0,0,m,col,f,stroke=stroke,sc=sc);c.restore()
def music(path,dur,bpm,chords,style,hits=(),seed=1):
    sr=44100;n=int(sr*dur);o=np.zeros(n);r=np.random.default_rng(seed);b=60/bpm
    def add(t,x):
        k=int(t*sr);x=x[:max(0,n-k)];o[k:k+len(x)]+=x
    if style=='mystery':
        bar=4*b;i=0
        while i*bar<dur:
            m=int(sr*bar*1.15);ts=np.arange(m)/sr;env=np.sin(np.pi*np.minimum(1,ts/(bar*1.15)))**.7
            for f in chords[i%len(chords)]:add(i*bar,.06*env*(np.sin(2*np.pi*f*ts)+.4*np.sin(2*np.pi*f*1.004*ts)+.2*np.sin(4*np.pi*f*ts)))
            for k in range(8):
                f=chords[i%len(chords)][[0,2,1,3,2,3,1,2][k]]*4;ts2=np.arange(int(sr*.7))/sr;add(i*bar+k*b/2,.05*np.sin(2*np.pi*f*ts2+.8*np.sin(2*np.pi*f*3.01*ts2)*np.exp(-ts2*12))*np.exp(-ts2*6))
            ts3=np.arange(int(sr*.5))/sr
            for k in(0,2.5):add(i*bar+k*b,.28*np.sin(2*np.pi*(42*ts3+7*(1-np.exp(-ts3*25))))*np.exp(-ts3*9))
            i+=1
    else:
        k=0
        while k*b/2<dur-.3:
            ch=chords[(k//8)%len(chords)];ts=np.arange(int(sr*.45))/sr;t=k*b/2+(.045 if k%2 else 0)
            f=ch[[0,2,3,1,2,0,3,2][k%8]]*2;add(t,.11*(np.sin(2*np.pi*f*ts)+.35*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*11))
            if k%4 in(0,3):add(t,.2*np.sin(2*np.pi*ch[0]/2*ts)*np.exp(-ts*5))
            if k%4==0:add(t,.3*np.sin(2*np.pi*(50*ts+8*(1-np.exp(-ts*32))))*np.exp(-ts*14))
            if k%4==2:add(t,.07*r.standard_normal(4200)*np.exp(-np.arange(4200)/900))
            add(t,.02*np.diff(r.standard_normal(1501))*np.exp(-np.arange(1500)/300));k+=1
    for s in hits:
        m=int(sr*.6);x=np.convolve(np.diff(r.standard_normal(m+1)),np.ones(7)/7,'same');add(max(0,s-.35),.3*x*np.sin(np.pi*np.arange(m)/m)**3)
    o*=np.minimum(1,(dur-np.arange(n)/sr)/.8);o=o/np.abs(o).max()*.6
    w=wave.open(path,'wb');w.setparams((1,2,sr,n,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
FR=None
def _f(i):return FR(i/FPS).tobytes()
def main(frame,dur,name,mus):
    global FR;FR=frame
    if sys.argv[1]=='still':
        th=[cv2.resize(frame(float(t)),(432,768),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]
        while len(th)%5:th.append(th[-1]*0)
        cv2.imwrite(name+'_sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(th[k:k+5]) for k in range(0,len(th),5)]),cv2.COLOR_RGB2BGR))
    else:
        mus(name+'_music.wav')
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {name}_music.wav -c:v libx264 -preset fast -crf 20 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest {name}_out.mp4'.split(),stdin=subprocess.PIPE)
        with Pool(cpu_count()) as pool:
            for b in pool.imap(_f,range(int(FPS*dur)),4):p.stdin.write(b)
        p.stdin.close();p.wait()
