from forms import *
import csv
for k in ['Mz','Fz']:
 path=out/'data'/(k+'-move.csv')
 rows=list(csv.reader(path.open()))
 for i in range(40,60):
  p=work/k/'pose'/('%03d.npz'%i)
  g=dict(np.load(p));x,y,z=g['v'].T
  g['v2'][:,1]=np.maximum(120,g['v2'][:,1])
  rows[i+1][5]=min(z[(abs(x)<232)&(y>=120)&(y<=450)&(z>220)],default=999)-405
  np.savez(p,**g)
 with path.open('w',newline='') as fp:csv.writer(fp).writerows(rows)
