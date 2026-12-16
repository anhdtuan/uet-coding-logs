a=list(map(str,input().split()))
d={}
for i in range(0,len(a)-1,2):
  if(a[i+1] not in d):
    d[a[i+1]]=a[i]
print(d)