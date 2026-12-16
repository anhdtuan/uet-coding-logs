a=list(map(int,input().split()))
k=int(input())
d=[]
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if(a[i]+a[j]==k):
      if((a[i],a[j]) not in d):
        d.append((a[i],a[j]))
d.sort()
print(d)