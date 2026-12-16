n=int(input())
d={}
while(n!=0):
  k,v=input().split()
  v=int(v)
  if(k not in d):
    d[k]=v
  else:
    d[k]+=v
  n-=1
for k,v in d.items():
  print(k,v,end='\n')
  