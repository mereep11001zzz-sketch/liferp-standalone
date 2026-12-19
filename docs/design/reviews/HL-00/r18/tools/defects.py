from boards import *
for k in ['Mzs','Fzr']:
 r=load(k)
 for i in [6,11]:
  view(k+'-risk'+str(i),[(k,p+str(i) if p!='poses/' else p+'%03d'%i,-27)for p in ['trial1','trial2','poses/']],440,443,r.J-72,423,-165)
for a in [0,90]:
 for s in 'MF':
  view(s+'-turn'+str(a),[(s+'z'+q,'poses/011',a) for q in ['r','t','s','','f','m']],607,620,1270,360,x=153)
flush('defects')
