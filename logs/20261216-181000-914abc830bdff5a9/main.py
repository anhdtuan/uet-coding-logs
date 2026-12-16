d={}
ans={}
n=int(input())
for i in range(n):
  k,v=input().split()
  v=int(v)
  if(k not in d):
    d[k]=v
k1=int(input())
for k,v in d.items():
  if(v>k1):
    ans[k]=v
ans=dict(sorted(ans.items()))
if(ans!={}):
  for i in ans:
    print(i,ans[i],end='\n')
else:
  print("EMPTY")