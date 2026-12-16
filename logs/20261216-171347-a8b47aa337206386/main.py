a=list(map(int,input().split()))
d={}
for i in a:
  if(i not in d):
    d[i]=1
  else:
    d[i]+=1
temp=-1
for k,v in d.items():
  temp=max(temp,v)
d=dict(sorted(d.items()))
for k,v in d.items():
  if(v==temp):
    print(k)
    break