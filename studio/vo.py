import numpy as np,soundfile as sf,subprocess
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=[(0,1.7,"Every country has a superpower."),(1.776,4.42,"Canada's? Lakes. More than any other country on Earth."),(4.493,7.95,"Switzerland has enough bunker space for basically everyone who lives there."),(8.069,10.3,"Iceland gets almost all its electricity"),(10.379,13.1,"from rivers... and volcanoes."),(13.235,16.25,"Chile digs up about a quarter of the world's copper."),(16.347,19.2,"Pakistan has five of the fourteen tallest mountains on the planet."),(19.261,21.7,"And America? More airports than anybody else."),(21.734,24.3,"So... what's your country's superpower?")]
sr=24000;o=np.zeros(int(sr*25))
def syn(t,s):
    a,_=k.create(t,voice='am_michael',speed=s,lang='en-us');i=np.where(np.abs(a)>.01)[0];return a[i[0]:i[-1]+600]
for a,b,t in L:
    x=syn(t,1.0);d=len(x)/sr;s=d/(b-a)
    if s>1.02 or s<.95:
        s=max(.95,min(1.5,s));x=syn(t,s)
    print(f'{a} want {b-a:.2f} natural {d:.2f} speed {s:.2f} got {len(x)/sr:.2f}')
    i=int(a*sr);x=x[:len(o)-i];o[i:i+len(x)]+=x
sf.write('vo.wav',o/np.abs(o).max()*.9,sr)
