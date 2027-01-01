"""Builds gull_geo.json: land rings in miles around each farthest-from-the-sea point, so a drawn circle is a true distance circle.
args: uk10.json (UK and neighbours from world-atlas countries-10m)"""
import json,sys,numpy as np
W=json.load(open('world.json'))['features'];U=json.load(open(sys.argv[1]))
# name, lat, lon, published miles to the coast, features, highlighted country
Q=[('uk',52.727,-1.620,70,U,'United Kingdom'),('au',-23.17,132.27,570,W,'Australia'),('us',43.36,-101.97,1025,W,'United States of America'),('cn',45.30,88.14,1560,W,None)]
def proj(a,la,lo):
    l,p=np.radians(a).T;p0,l0=np.radians([la,lo]);d=np.arccos(np.clip(np.sin(p0)*np.sin(p)+np.cos(p0)*np.cos(p)*np.cos(l-l0),-1,1))*3958.8
    z=np.arctan2(np.sin(l-l0)*np.cos(p),np.cos(p0)*np.sin(p)-np.sin(p0)*np.cos(p)*np.cos(l-l0));return np.stack([d*np.sin(z),-d*np.cos(z)],-1)
O={}
for k,la,lo,R,F,hi in Q:
    seen={};rings=[]
    for f in F:
        n=f['properties']['name']
        if n=='Antarctica':continue
        for p in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']]):
            for j,r in enumerate(p):
                a=np.array(r,float)
                if j==0:
                    for q in a:seen.setdefault((round(q[0],4),round(q[1],4)),set()).add(n)
                xy=proj(a,la,lo)
                if np.hypot(*xy.T).min()<R*2.2:rings.append([int(n==hi),[[round(float(u),1),round(float(v),1)] for u,v in xy]])
    co=np.array([q for q,s in seen.items() if len(s)==1 and not(k=='cn' and 44<q[0]<100 and 36<q[1]<48)]);xy=proj(co,la,lo);d=np.hypot(*xy.T);hit=[]
    for i in np.argsort(d):
        g=np.arctan2(xy[i,1],xy[i,0])
        if all(abs((g-h[0]+np.pi)%(2*np.pi)-np.pi)>1 for h in hit):hit.append((float(g),float(d[i]),co[i].tolist()))
        if len(hit)==3:break
    print(k,R,[(round(h[1]),h[2]) for h in hit]);O[k]=dict(R=R,rings=rings,hit=[h[0] for h in hit if h[1]<R*1.08])
json.dump(O,open('gull_geo.json','w'),separators=(',',':'))
