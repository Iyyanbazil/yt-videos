"""align.py wav json : forced word alignment with pocketsphinx, rewrites the caption start times."""
import sys,json,re,numpy as np,soundfile as sf
from pocketsphinx import Decoder
import cv2
a,sr=sf.read(sys.argv[1]);T=json.load(open(sys.argv[2]))
NUM={'10':'ten','1':'one','200,000.':'two hundred thousand','#1':'number one','70':'seventy','570.':'five hundred and seventy','1,000!':'a thousand','1,500':'fifteen hundred','18':'eighteen','600':'six hundred','7':'seven','8':'eight','326':'three hundred twenty six','272.':'two seventy two','1957.':'nineteen fifty seven','14':'fourteen','20':'twenty','1st,':'first','1659,':'sixteen fifty nine','24-year':'twenty four year','24':'twenty four','2013,':'twenty thirteen','3,150':'thirty one hundred and fifty','4,000.':'four thousand','13':'thirteen','16':'sixteen','16?':'sixteen','6,700':'sixty seven hundred','30':'thirty','50':'fifty'}
ALT={'flattest':'flat test','whittier':'witty her','quoddy':'quality','valeriana':'valerie anna','lidar':'lie dar'}
for r in T:
    x=a[int(max(0,r['t']-.1)*sr):int((r['e']+.1)*sr)];n=int(len(x)*16000/sr);y=np.interp(np.arange(n)*sr/16000,np.arange(len(x)),x);pcm=(y*30000).astype('<i2').tobytes()
    ws=[];own=[]
    for i,(_,c) in enumerate(r['cap']):
        for w in c.split():
            s=NUM.get(w) or re.sub(r"[^a-z' ]",'',w.lower());s=ALT.get(s,s)
            for q in s.split():ws.append(q);own.append(i)
    try:
        d=Decoder(samprate=16000,loglevel='FATAL');d.set_align_text(' '.join(ws));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
        seg=[s for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
        assert len(seg)==len(ws),(len(seg),len(ws))
        for i in range(len(r['cap'])):
            r['cap'][i][0]=round(max(0,r['t']-.1)+seg[own.index(i)].start_frame/100,3)
        r['w']=[[round(max(0,r['t']-.1)+s.start_frame/100,2),s.word] for s in seg]
    except Exception as ex:print('KEEP estimate',r['text'],repr(ex))
json.dump(T,open(sys.argv[2],'w'),indent=0)
for r in T:print(r['t'],r['e'],r['cap'])
