from field import *
import secrets,hashlib
views=out/'views'
jobs=[]
sequence={}
for s in 'MF':
 h=1250-84*(s=='F')
 seq=[s+i for i in ['','u','d','f']]
 path=out/'data'/'blind.json'
 if path.is_file():seq=read(path)[s]
 else:secrets.SystemRandom().shuffle(seq)
 sequence[s]=seq
 for a in (0,40,90,138):
  for kind,ids in [('pilot',[s+'12',s]),('blind',seq),('sizes',['Fs','F','Fl'])]:
   if kind=='sizes' and s!='F':continue
   jobs.append([str(views/f'{kind}-{s}-{a}'),[[k,'outer',a,0,0,h,0] for k in ids],652,490,656])
 for f in (10,90,116,32):
  for a in (25,126):
   jobs.append([str(views/f'arm-{s}-{f}-{a}'),[[k,f,a,0,0,h+55,0] for k in (s+'12',s)],635,478,656])
write(path,sequence)
write(w/'pilot.json',jobs)
