from anatomy import *
for k in sys.argv[1:]:
 r=load(k);d=r.root;g=np.load(d/'skin.npz');v=g['v'];t=g['t']
 w=np.load(d/'bind.npz');e=t.ravel();a=np.roll(t,1,1).ravel()
 names=list(json.loads((d/'bones.json').read_text())['bones'])
 for i in [6,28,68,108,125,148]:
  x=np.load(d/('poses/%03d.npz'%i))['v'];D=length(x[e]-x[a]);u=np.argmax(D-length(v[e]-v[a]))
  print(i,round(D[u],2),sum(D>30))
  for p in [a[u],e[u]]:print(v[p].round(2),x[p].round(1),{names[h]:round(float(q),2)for h,q in zip(w['indices'][p],w['weights'][p]) if q>.01})
