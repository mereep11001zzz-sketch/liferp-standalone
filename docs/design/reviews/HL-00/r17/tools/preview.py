from shoot import *
for k in sys.argv[1:]:
 r=load(work/k)
 add(k+'-arm',[(k,'arm',t) for t in [0,36,134]],1420,1120,r.joint,403)
 add(k+'-bend',[(k,n,70) for n in ['squat','chair']],1310,1600,755,463)
 add(k+'-hand',[(k,n,-35) for n in ['portrait','pinch','fist']],285,297,r.j['wrist.L'][2]-79,337,-16,r.j['wrist.L'][0])
 add(k+'-face',[(k,n,24) for n in ['face','blink','jaw']],247,295,r.eye,341)
save('inspect')
