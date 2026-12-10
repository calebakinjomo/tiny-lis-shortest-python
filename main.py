import bisect,glob
f=glob.glob('/input/*')[0]
g=open('/output/%sout'%f[7:-2],'w')
for _ in[0]*next(t:=map(int,open(f).read().split())):
 a=[]
 for _ in[0]*next(t):a[(j:=bisect.bisect_left(a,x)):j+1]=[x:=next(t)]
 print(len(a),file=g)