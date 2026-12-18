from field import *
order=['MA','Mbase','MB','FA','Fbase','FB']
write(w/'distance.json',[[str(out/'views'/('distance-'+tier+str(f))),[[k,tier+str(f),17,0,0,860,0] for k in order],845,1930,323] for tier in ['near','far'] for f in [1,492]])
