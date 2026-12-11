from glob import*
from os import makedirs
from bisect import*
makedirs("/output",exist_ok=1)
for f in glob("/input/*.in"):
 d=[*map(int,open(f).read().split())];i=1;o=[]
 for _ in[0]*d[0]:
  b=[]
  for x in d[i+1:i+1+d[i]]:
   j=bisect_left(b,x);b[j:j+1]=x,
  i+=d[i]+1;o+=len(b),
 print(*o,sep="\n",file=open("/output/"+f[7:-3]+".out","w"))
