n=input()
k=int(input())
ans=0
for i in range(0,len(n)-k,1):
  ans=max(ans,(n[i:i+k]).join())