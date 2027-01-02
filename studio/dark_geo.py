"""Builds dark_geo.npz for dark.py: real ABS "very remote" areas (2016 edition, CC BY, from the absmapsdata package, pickled by hand as ra.pkl),
town populations (all-the-cities, GeoNames), coast and EU countries (Natural Earth), all on equal-area projections. args: ra.pkl cities.json"""
import sys,json,pickle,numpy as np,cv2
from pyproj import Transformer
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union,transform
K=1.6;N=3400 # km per pixel, texture size
P=Transformer.from_crs(4326,'+proj=aea +lat_1=-18 +lat_2=-36 +lat_0=-27 +lon_0=133.5 +datum=WGS84 +units=km',always_xy=True)
px=lambda x,y:(x/K+N/2,-y/K+N/2)
ra=pickle.load(open(sys.argv[1],'rb'));A={}
mask=np.zeros((N,N),np.uint8);land=np.zeros((N,N),np.uint8);S=2
def draw(im,pg,v):
    for ring,val in [(pg[0],v)]+[(h,0) for h in pg[1:]]:
        r=np.array(ring);a=np.stack(px(*P.transform(r[:,0],r[:,1])),1);cv2.fillPoly(im,[np.round(a*16).astype(np.int32)],val,cv2.LINE_8,4)
for r,g in ra:
    k=r[1]
    if r[3]=='Other Territories' or g is None:continue
    A[k]=A.get(k,0)+float(r[4])
    for pg in g:
        pg=pg if isinstance(pg,list) else [pg]
        draw(land,pg,255)
        if k.startswith('Very'):
            t=np.zeros_like(mask);draw(t,pg,255);mask|=t
print({k:round(v) for k,v in A.items()});T=sum(A.values());print('total',T,'very remote share',A['Very Remote Australia']/T)
land=cv2.morphologyEx(land,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));mask&=land
print('pixel areas',(land>0).sum()*K*K,(mask>0).sum()*K*K)
C=[c for c in json.load(open(sys.argv[2])) if c['country']=='AU'];R=np.random.default_rng(3);pts=[];big=[];inn=0
for c in C:
    lo,la=c['loc']['coordinates'];x,y=px(*P.transform(lo,la));p=c['population']
    if not(0<x<N and 0<y<N) or p<200:continue
    iv=mask[int(y),int(x)]>0;inn+=p*iv;big.append((x,y,p,iv,c['name']))
    n=max(1,int(round(p/1500)));s=(.55+.0022*np.sqrt(p)*2.2)/K*2.2
    q=R.standard_normal((n*3,2))*s+[x,y];q=q[land[np.clip(q[:,1].astype(int),0,N-1),np.clip(q[:,0].astype(int),0,N-1)]>0][:n]
    for a in(q if len(q) else [[x,y]]):pts.append((*a,min(1,p/1500)))
big.sort(key=lambda b:-b[2]);print('towns',len(big),'people in towns inside the dark area',inn,[b[4] for b in big[:14]])
# EU as equal dots of 1,000 square km, and the same number of slots in the dark area
EU='Austria Belgium Bulgaria Croatia Cyprus Czechia Denmark Estonia Finland France Germany Greece Hungary Ireland Italy Latvia Lithuania Luxembourg Malta Netherlands Poland Portugal Romania Slovakia Slovenia Spain Sweden'.split()
Q=Transformer.from_crs(4326,'+proj=laea +lat_0=52 +lon_0=12 +datum=WGS84 +units=km',always_xy=True)
f={x['properties']['name']:x for x in json.load(open('world.json'))['features']};assert all(e in f for e in EU),[e for e in EU if e not in f]
import shapely
E_=[];tot=0
for i,e in enumerate(EU):
    g=shape(f[e]['geometry']).buffer(0);g=g.intersection(Polygon([(-12,34),(36,34),(36,72),(-12,72)]));g=transform(lambda x,y,z=None:Q.transform(x,y),g);tot+=g.area;E_.append(g)
st=np.sqrt(1000);gx,gy=np.meshgrid(np.arange(-2700,2700,st),np.arange(-2700,2700,st));eu=[]
for i,g in enumerate(E_):
    m=shapely.contains_xy(g,gx.ravel(),gy.ravel())
    for x,y in zip(gx.ravel()[m],gy.ravel()[m]):eu.append((x/K,-y/K,i))
eu=np.array(eu);print('EU in Europe km2',round(tot),'dots',len(eu))
d=st/K;sx,sy=np.meshgrid(np.arange(0,N,d),np.arange(0,N,d));sx=sx.ravel();sy=sy.ravel();m=mask[sy.astype(int),sx.astype(int)]>0;sl=np.stack([sx[m],sy[m]],1);print('slots',len(sl))
np.savez_compressed('dark_geo.npz',mask=mask,land=land,pts=np.array(pts,np.float32),big=np.array([b[:4] for b in big],np.float32),eu=eu.astype(np.float32),slots=sl.astype(np.float32))
cv2.imwrite(sys.argv[3],cv2.resize(land//3+mask//2,(900,900)))
