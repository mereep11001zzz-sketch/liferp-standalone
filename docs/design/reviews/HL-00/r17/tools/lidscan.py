from forms import *
from apertures import patch
import inspect
def plan(smile,f):return [smile,f]
for k in ['Mz','Fz']:
 d=work/k;r=load(d);p=json.loads((d/'boundaries.json').read_text())
 src=(out/'history/closed2.py').read_text().split('def extras')[0];src='def patch'+src.split('def patch')[1]
 tests=[src,src.replace("z+=S(blink","z+=S(i,.56,.88)*(d0+slope*xcoord-line*i)\n  z+=S(blink"),
 src.replace("z+=S(blink","z+=S(i,.56,.88)*(d0+slope*xcoord-line*i)\n  z+=S(blink").replace("-.80*x*x","-.72*x*x").replace("-.79*x*x","-.72*x*x"),
 src.replace("z+=S(blink","z+=S(i,.56,.88)*(d0+slope*xcoord-line*i)\n  z+=S(blink").replace("  return np.stack","  return np.stack").replace("y+=S(blink,.57,1)*S(i,.41,.84)*(shell-y)","y+=S(i,.52,.87)*(shell-y)")]
 tests.extend([q.replace('z+=S(i,.56,.88)','z+=S(blink,0,.50)*S(i,.56,.88)').replace('y+=S(i,.52,.87)','y+=S(blink,0,.50)*S(i,.52,.87)') for q in tests[1:]])
 tests.extend([tests[4].replace('-.80*x*x','-(.80-'+str(a)+'*S(blink,0,.5))*x*x').replace('-.79*x*x','-(.79-'+str(a-.01)+'*S(blink,0,.5))*x*x') for a in [.08,.12,.16]])
 stack=[]
 for test in tests:
  exec(test)
  stack.append([[[patch(p['eye'+str(side)],r.j['eye.L'][1],blink=b,smile=u) for b in [0,.259259,.5,.740741,1]] for side in [-1,1]] for u in [0,1]])
 np.save(work/(k+'-lids.npy'),stack)
np.save(work/'rims.npy',grid(10,80))
