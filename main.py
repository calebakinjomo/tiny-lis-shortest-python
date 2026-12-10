from bisect import*
from glob import*
f=glob('/input/*')[0]
v=open(f).read().split()
g=open('/output/'+f[7:-2]+'out','w')
i=1
while i<len(v):
 n=int(v[i]);i+=1;a=[]
 for x in map(int,v[i:i+n]):a[(j:=bisect_left(a,x)):j+1]=x,
 i+=n;print(len(a),file=g)