d={}
ans={}
n=int(input())
for i in range(n):
  k,v=input().split()
  v=int(v)
  if(k not in d):
    d[k]=v
k=int(input())
print(d)