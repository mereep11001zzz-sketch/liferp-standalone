from anatomy import *
import fast_simplification as fs
import shutil
def simplify(k,kind):
 r=load(k);g=np.load(r.root/'skin.npz');v,t=g['v'],g['t']
 near=kind=='Near';w=np.load(r.root/'bind.npz')
 x,y,z=v.T;d=r.j['wrist.L'][2]-z
 keep=((abs(x)>r.sp+87)&(d>0))|(z<9)|((abs(x)<64)&(y<-51)&(z>r.I-93)&(z<r.I+26))|((abs(x)<18)&(r.H-z>48)&(r.H-z<205))
 safety=base/'data'/(k+kind+'-protect.json')
 if safety.exists():
  from scipy.spatial import cKDTree
  keep|=cKDTree(json.loads(safety.read_text())).query(v)[0]<18
 if near:keep|=(z>r.I-92)|(abs(z-r.j['knee.L'][2])<44)
 from contract import simplify_edges
 pos,f,remap,rev=simplify_edges(v,t,keep,68000 if near else 31000)
 j=0;ids=[];aux=[];total=0
 for n,(l,_,_,M,part) in r.m.items():
  if l!=5:continue
  a,b=part.shape[:2];numbers=(16,26) if near and n.startswith('Globe') else (12,20) if n.startswith('Globe') else ((8,10) if near else (6,7))
  aa,bb=numbers;ix=np.arange(a*b).reshape(a,b)[np.rint(np.linspace(0,a-1,aa)).astype(int)][:,np.rint(np.linspace(0,b,bb,endpoint=False)).astype(int)].ravel()
  ids.extend(ix+j);aux.append(tri(aa,bb)+total);total+=len(ix);j+=a*b
 target=work/(k+kind);target.mkdir(exist_ok=True)
 np.savez(target/'skin.npz',v=pos,t=f.astype('i'),v1=g['v1'][ids],t1=np.vstack(aux),bones=g['bones'][ids])
 np.savez(target/'bind.npz',**{n:w[n][remap] for n in w.files})
 shutil.copyfile(r.root/'bones.json',target/'bones.json')
 np.savez(target/'map.npz',idx=remap,rev=rev)
 print(target.name,len(f),len(np.vstack(aux)))
if __name__=='__main__':
 for k in sys.argv[1:]:
  for kind in ['Near','Far']:simplify(k,kind)
