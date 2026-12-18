from field import *
jobs=[]
for s in 'MF':
 for f in [1,90,116,492,544,174,188]:
  knee=f in [492,544]
  for a in ([46,90] if knee else [33] if f in [174,188] else [0,40,90,138]):
   D=(84 if s=='F' else 0)
   H,x,y,z,b,c=(0,0,-140,489 if f==492 else 430,675,662) if knee else ((0,0,0,1572-90*(s=='F'),246,275) if f in [174,188] else (0,0,0,1246-D,723,614))
   jobs.append([str(out/'views'/f'match-{s}-{f}-{a}'),[[s+'13',f,a,x,y,z,H],[s+'base','@'+str(f),a,x,y,z,H]],b,c,537])
   if a in [33,40,46]:jobs.append([str(out/'views'/f'crosslight-{s}-{f}'),[jobs[-1][1][1]],b,c,537,2.64])
write(w/'match.json',jobs)
write(w/'top.json',[j for j in jobs if j[1][0][1] not in [492,544,'@492','@544']])
