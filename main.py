from glob import*
from bisect import*
for f in glob('/input/*'):
 a=[*map(int,open(f).read().split())];o='';i=1
 for _ in range(a[0]):
  n=a[i];i+=1;d=[]
  for x in a[i:i+n]:j=bisect_left(d,x);d[j:j+1]=x,
  i+=n;o+=f'{len(d)}\n'
 open('/output/'+f[7:-3]+'.out','w').write(o)