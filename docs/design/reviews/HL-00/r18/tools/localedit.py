"""A single edit to the reopened left elbow flexor volume. Work only in a derivative dump."""
from anatomy import *
from sections import *
import shutil
from renew import resample
for s in 'MF':
 k=s+'z';n=k+'edit';d=Path(os.environ['DUMP']);(d/n).mkdir(exist_ok=True)
 shutil.copyfile(d/k/'parts.json',d/n/'parts.json')
 parts=dict(np.load(d/k/'sculpt.npz'))
 name='Biceps short.L';x=parts[name].reshape(load(k).m[name][-1].shape)
 u=np.linspace(0,1,len(x));x+=(x-x.mean(1,keepdims=True))*(.36*np.sin(np.pi*u)**2)[:,None,None]
 np.savez(d/n/'sculpt.npz',**parts);resample(n)
 a,b=load(k),load(n)
 v,w=a.m[name][-1],b.m[name][-1]
 delta=dict(tissues=[q for q in a.m if not np.array_equal(a.m[q][-1],b.m[q][-1])],maxMM=length(v-w).max(),ends=length(v[[0,-1]]-w[[0,-1]]).max(),joint=max(length(a.j[q]-b.j[q])for q in a.j))
 save(base/('data/'+s+'-edit.json'),delta)
 board([k,n],['25','52','78'],s+'-local.png')
 view(s+'-regenerate',[(key,'skin',yaw)for yaw in [0,60]for key in [k,n]],360,493,a.J-154,395,a.sp+60)
flush('edit')
