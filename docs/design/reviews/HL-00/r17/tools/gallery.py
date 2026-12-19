from shoot import *
for k in sys.argv[1:]:
 r=load(work/k);s=k[0];old=s+'a'
 views(k,'portrait','try-'+k,r.eye-12)
 for role,yaws,w,h,z in [('hip',[0,43],542,621,r.h-115),('mouth',[0,52,90],250,296,r.eye-14),('body',[0,78],863,1880,901)]:
  add(k+'-'+role,[(n,'portrait',ang) for ang in yaws for n in [old,k]],w,h,z,456)
save('gallery')
