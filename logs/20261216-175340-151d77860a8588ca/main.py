a=list(map(str,input().split()))
k=int(input())
d={}
for i in range(0,len(a)-1,2):
  if(a[i] not in d and int(a[i+1])>k):
    d[a[i]]=int(a[i+1])
print(d)