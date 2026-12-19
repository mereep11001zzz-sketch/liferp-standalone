from compare import *
def trace(d):
 r=load(d);print(d.name)
 for name in ('bed','dense','rest','pose/008','pose/048'):
  if not (d/(name+'.npz')).exists():continue
  g=np.load(d/(name+'.npz'));v=g['v'];t=g['t'];x=v[:,0];edge=t[(x[t].min(1)<0)&(x[t].max(1)>=0)]
  p=v[edge].mean(1);p=p[p[:,2]<r.h+130]
  print(name,round(p[:,2].min()-r.h),len(p[p[:,2]<r.h-145]),end=' / ')
  if name not in ('rest','pose/008'):continue
  p=plane(v,t,-12,1).reshape(-1,3);x,y,z=p.T
  print([(h, np.unique(np.round(x[(x>0)&(abs(z-r.joint+h)<2)])).astype(int).tolist()[:9])for h in [0,60,90,110,130,150,180,205]])
 print()
if __name__=='__main__':
 for n in sys.argv[1:]:trace((Path(os.environ['HLBASE']) if n.startswith('@') else work)/n.strip('@'))
