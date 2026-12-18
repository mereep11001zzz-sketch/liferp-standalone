"""Run isolated face edits on a fixed grid. Keep the wrist and floor unrelated."""
from facetest import *
import hashlib
from concurrent.futures import ProcessPoolExecutor
cases={'base':{},'nose':dict(nose=3.2),'socket':dict(socket=1.25,eye=1.6),'jaw':dict(jaw=8.),'depth':dict(head_depth=11,head=-5),'muscle':dict(masseter=4),'fat':dict(fat=1.62),'dist':dict(dist=1.),'mouth':dict(mouth=3.),'ear':dict(ear=3.)}
def person(k):
 r=one(k[0],cases[k[1:]],k[1:])
 write(w/k/'parts.json',dict(part={name:hashlib.sha256(x['v'].tobytes()).hexdigest() for name,x in r.items.items()},anchors=r.j))
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=2) as ex:list(ex.map(person,[s+k for k in cases for s in 'MF']))
