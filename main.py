import os
from bisect import*
e='MAKEFUN_%s_DIR'
d=os.getenv(e%'INPUT','/input')
f=os.listdir(d)[0];r=''
for l in[*open(d+'/'+f)][2::2]:
 t=[]
 for x in map(int,l.split()):i=bisect_left(t,x);t[i:i+1]=[x]
 r+=f'{len(t)}\n'
open(os.getenv(e%'OUTPUT','/output')+'/'+f[:-2]+'out','w').write(r)
