import bisect as b,glob;n=next
f=glob.glob('/input/*')[0]
g=open(f'/output/{f[7:-2]}out','w')
for _ in[0]*n(t:=map(int,open(f).read().split())):
 a=[]
 for _ in[0]*n(t):a[(j:=b.bisect_left(a,x)):j+1]=[x:=n(t)]
 print(len(a),file=g)