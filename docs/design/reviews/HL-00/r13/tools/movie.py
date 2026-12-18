from field import *
jobs=[]
for s in 'MF':
 d=w/s
 for i,f in enumerate(range(69,148,2)):
  data=np.load(d/'outer.npz');np.savez(d/str(f),v=np.load(d/'motion'/f'{f}.npy'),t=data['t'])
  jobs.append([str(w/f'clip{s}{i:03d}'),[[k,f,32,0,0,1300-84*(s=='F'),0] for k in [s+'12',s]],630,502,512])
write(w/'movie.json',jobs)
