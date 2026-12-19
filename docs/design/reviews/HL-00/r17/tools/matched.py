"""Counterfactuals and identical-camera review sheets. Supply r16 reference rebuild path in HLBASE."""
from shoot import *
from motion import Rig
import csv
def old_or_copy(s):
 base=Path(os.environ['HLBASE'])/(s+'z');trial=work/(s+'a')
 same={}
 for n in ['bed','dense','base','rest','portrait']:
  g=np.load(trial/(n+'.npz'));other=np.load(base/(n+'.npz'))
  same[n]=[bool(np.array_equal(other[p],g[p])) for p in other.files]
  if n=='rest':assert all(same[n])
 # Use r16 motion evaluated by the original operators, not the new abduction test.
 dest=trial/'pose';dest.mkdir(exist_ok=True)
 for i in list(range(20))+[24,28,48,100,103,114,116,127,130,139]:
  name='%03d.npz'%i
  a=np.load(base/'pose'/name);np.savez(dest/name,v=a['v'],t=a['t'],v1=a['v1'],t1=a['t1'])
 return same
def pair():
 check={}
 for s in 'MF':
  k=s+'z';r=load(work/k);old=s+'a';check[s]=old_or_copy(s)
  for yaw in [0,39,90,180]:
   add(s+'-vs'+str(yaw),[(n,'portrait',yaw) for n in [old,k]],846,1880,902,668)
  for yaw in [0,39,90]:
   add(s+'-neutral'+str(yaw),[(n,'portrait',yaw) for n in [old,k]],248,302,r.eye-13,666)
  for yaw in [0,37,165]:
   for lab,idx in [('up',[0,4,8,19])]:
    for i in idx:
     add(s+'-'+lab+str(yaw)+'f'+str(i),[(n,'pose/%03d'%i,yaw) for n in [old,k]],740,567,r.joint-95,571)
  for slot,frames,yaw,W,H,Z in [('faces',[103,116,130],35,244,304,r.eye-13),('flex',[24,28,48],85,1096,1728,834),('motion',[4,8,19],8,796,624,r.joint-95)]:
   add(s+'-oldnew-'+slot,[(n,'pose/%03d'%f,yaw) for f in frames for n in [old,k]],W,H,Z,390)
 write(out/'data/baseMatch.json',check)
 (work/'arms').mkdir(exist_ok=True)
 for f in range(20):
  jobs.append([str(work/'arms'/('%03d'%f)),[[k,'pose/%03d'%f,17,0,0,1348 if k[0]=='M' else 1259,0] for k in ['Ma','Mz','Fa','Fz']],643,577,429])
 save('matched')
def sizes():
 for s in ['Fzsmall','Fzlarge']:
  r=Rig(s);e=np.load(r.d/'portrait.npz')
  for f,t in [(0,0),(4,.5),(8,1),(19,0)]:
   p,m=r.lift(t);dest=r.d/'pose';dest.mkdir(exist_ok=True)
   np.savez(dest/('%03d.npz'%f),v=p,t=r.t,v1=e['v1'],t1=e['t1'])
 for i in [0,4,8,19]:
  for yaw in [0,43,158]:
   add('F-support'+str(yaw)+'f'+str(i),[(k,'pose/%03d'%i,yaw) for k in ['Fzsmall','Fz','Fzlarge']],715,566,1242,527)
 save('support')
if __name__=='__main__':
 if 'sizes' in sys.argv:sizes()
 else:pair()
